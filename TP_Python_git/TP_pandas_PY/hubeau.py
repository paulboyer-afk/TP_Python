 # coding: utf-8

"""
Interface python avec l'API Hubeau © 2025 by Jeremy Fix is licensed under CC BY-SA 4.0. To view a copy of this license, visit https://creativecommons.org/licenses/by-sa/4.0/ 

It offers several classes for interfacing with some of the Hub'eau API endpoints : Ecoulement, Hydrobiologie, Temperature, QualiteCoursEau, Poisson
"""

# Standard imports
import logging
import requests
import urllib
from typing import Union, List, Any
from pathlib import Path
import datetime
import pickle

# External imports
import pandas as pd

def last_day_of_month(any_day: datetime.datetime) -> datetime.datetime:
    """
    Computes the last day of the month of the provided datetime. Also handles the case of december

    From: https://stackoverflow.com/a/13565185
    """
    # The day 28 exists in every month. 4 days later, it's always next month
    next_month = any_day.replace(day=28) + datetime.timedelta(days=4)
    # subtracting the number of the current day brings us back one month
    return next_month - datetime.timedelta(days=next_month.day)

def encode_options(options: str) -> str:
    return urllib.parse.quote(options)

def issue_request(url: str, options: dict[str, Union[str, int, List[Any]]]) -> dict:
    """
    Issue a request providing the base url and the options

    Returns:
        response_json (dict): the dictionnary containing the results of the request
        status_code (int): the status code of the request

    Status codes :

        200 : Ok
        206 : results remaining
        400 : Incorrect request
        401 : Unauthorized
        403 : Forbidden
        404 : Not Found
        500 : Internal server error
    """

    # Convert the options to strings and merge them with the appropriate encoding of the separators
    options_list = []
    for k, v in options.items():
        if isinstance(v, str):
            options_list.append(f"{k}={v}")
        elif isinstance(v, list):
            v = map(str, v)
            options_list.append(f"{k}={encode_options(','.join(v))}")
        elif isinstance(v, int):
            options_list.append(f"{k}={v}")
        else:
            raise ValueError(f"One option value is of type {type(v)}, I cannot handle it")
    
    options_str = ""
    if len(options_list) != 0:
        options_str = "?" + "&".join(options_list)

    # Prepare the URL to request the data
    request_url = f"{url}{options_str}" 
    logging.info(f"Calling the URL : {request_url}")

    # Trigger the request
    response = requests.get(request_url)
    try:
        response_json = response.json()
    except requests.exceptions.JSONDecodeError:
        logging.error(f"Failed to get the data from the request {request_url}")
        logging.error(f"The response we got was {response}")
        logging.error("Usually, the issue comes from the server, re-running the request, it will satistically succeed.")
        raise


    data_json = response_json['data']

    # Check if we have remaining results to download
    # Hubeau API provides the data by pages and we may need to iterate
    # over these pages to get all the data
    next_url = response_json['next'] if "next" in response_json else None
    while next_url is not None:
        logging.info(f"Next page, calling the URL : {next_url}")
        response = requests.get(next_url)
        try:
            response_json = response.json()
        except requests.exceptions.JSONDecodeError:
            logging.error(f"Failed to get the data from the request {request_url}")
            logging.error(f"The response we got was {response}")
            logging.error("Usually, the issue comes from the server, re-running the request, it will satistically succeed.")
            raise

        # Get the URL to the next page
        next_url = response_json['next'] if "next" in response_json else None

        # Accumulate the collected data
        data_json += response_json['data']

    return data_json

class Hubeau:
    """
    Base class for interacting with the Hubeau API
    It provides a generic get_data() method to request the data
    """
    
    def __init__(self, base_url: str, suffix: str, begin_time_field: str, end_time_field: str, cached:bool = True):
        self.base_url = base_url
        self.suffix = suffix
        self.cached = cached
        self.begin_time_field = begin_time_field
        self.end_time_field = end_time_field

    def get_data(self, year: int = None, **options):
        """

        Arguments:
            year(int) : the year for which we want to get the data (optional if begin_time_field=end_time_field=None)
            options(dict): a dictionnary with the options to provide for the request

        Returns
           pd_data(pd.DataFrame): a pandas dataframe with the requested data 
        """
        url = f"{self.base_url}/{self.suffix}"
        
        download_file = True
        if year is not None:
            cache_file = Path(url.replace('/','_') + f"{year}.cache")
        else:
            cache_file = Path(url.replace('/','_') + ".cache")

        if self.cached and cache_file.exists():
            logging.info(f"Try to load from cache file {cache_file}")
            try:
                with open(cache_file, "rb") as fh:
                    data_from_cache = pickle.load(fh)
                options_from_cache = data_from_cache["options"]
                if options_from_cache == options:
                    logging.info(f"Cache file matches, I will load it")
                    all_responses = data_from_cache["responses"]
                    download_file = False
                else:
                    logging.info(f"Cache file does not match, I will download the file")
            except:
                logging.info("Loading the cache failed for some reasons, I will download the file")

        # We chunk the year request into monthly request
        # We hope these chunks will be sufficiently small so that the num_pages x size 
        # does not exceed the limit of 20 000.

        if download_file:
            all_responses = [] 
            # Make a copy of the provided dictionnary so that we add our custom options
            # without altering the original dictionnay
            all_options = options.copy()

            if self.begin_time_field is not None and self.end_time_field is not None:
                assert(year is not None)
                    
                all_options[self.begin_time_field] = None
                all_options[self.end_time_field] = None

                for month in range(1, 13):
                    date_debut = f"{year}-{month}-01"
                    dfin = last_day_of_month(datetime.date(year=year, month=month, day=1))
                    date_fin = f"{dfin.year}-{dfin.month}-{dfin.day}"
                    all_options.update({self.begin_time_field: date_debut, 
                                    self.end_time_field: date_fin})
                    all_responses += issue_request(url, all_options)
            else:
                print("Using the all responses")
                all_responses += issue_request(url, all_options)

            if self.cached:
                logging.info(f"Caching the result on disk to {cache_file}")
                # Cache the result on disk
                data_to_cache = {}
                data_to_cache["options"] = options
                data_to_cache["responses"] = all_responses
                with open(cache_file, "wb") as f:
                    pickle.dump(data_to_cache, f)
        pd_data = pd.DataFrame(all_responses)
    
        return pd_data


def define_client_api(client):
    def client_api(year=None, **options):
        return client.get_data(year, **options)
    return client_api


class Hydrobiologie:
    """
    Interface to the Hubeau API for hydrobiology/taxons

    https://hubeau.eaufrance.fr/page/api-hydrobiologie

    It offers the 3 endpoints :
        - indices
        - stations_hydrobio
        - taxons
    """
    def __init__(self):
        base_url= "https://hubeau.eaufrance.fr/api/v1/hydrobio"
        self.clients = {
                "indices": Hubeau(base_url=base_url, suffix="indices", begin_time_field="date_debut_prelevement", end_time_field="date_fin_prelevement"),
                "stations_hydrobio": Hubeau(base_url=base_url, 
                                            suffix="stations_hydrobio", 
                                            begin_time_field=None, 
                                            end_time_field=None),
                "taxons": Hubeau(base_url=base_url, suffix="taxons", begin_time_field="date_debut_prelevement", end_time_field="date_fin_prelevement")
        }
                
        for k, v in self.clients.items():
            setattr(self, k, define_client_api(v))

class Temperature:
    """
    Interface to the Hubeau API for temperature

    https://hubeau.eaufrance.fr/page/api-temperature-continu

    It offers the 2 endpoints :
        - chronique, 
        - station,
    """
    def __init__(self):
        base_url = "https://hubeau.eaufrance.fr/api/v1/temperature"
        self.clients = {
                "chronique": Hubeau(base_url=base_url, suffix="chronique", begin_time_field="date_debut_mesure", end_time_field="date_fin_mesure"),
                "station": Hubeau(base_url=base_url, suffix="station", begin_time_field="date_debut_mesure", end_time_field="date_fin_mesure")
        }
                
        for k, v in self.clients.items():
            setattr(self, k, define_client_api(v))


class QualiteCoursEau:
    """
    Interface to the Hubeau API for physicochemistry

    https://hubeau.eaufrance.fr/page/api-qualite-cours-deau

    It offers the 4 endpoints :
        - analyse_pc, 
        - condition_environnementale_pc, 
        - operation_pc,
        - station_pc
    """
    def __init__(self):
        base_url = "https://hubeau.eaufrance.fr/api/v2/qualite_rivieres"
        self.clients = {
                "analyse_pc": Hubeau(base_url=base_url, suffix="analyse_pc", begin_time_field="date_debut_prelevement", end_time_field="date_fin_prelevement"),
                "condition_environnementale_pc": Hubeau(base_url=base_url, suffix="condition_environnementale_pc", begin_time_field="date_debut_prelevement", end_time_field="date_fin_prelevement"),
                "operation_pc": Hubeau(base_url=base_url, suffix="operation_pc", begin_time_field="date_debut_prelevement", end_time_field="date_fin_prelevement"),
                "station_pc": Hubeau(base_url=base_url, suffix="station_pc", begin_time_field="date_debut_prelevement", end_time_field="date_fin_prelevement")
        }
                
        for k, v in self.clients.items():
            setattr(self, k, define_client_api(v))

class Poisson:
    """
    Interface to the Hubeau API for poisson

    https://hubeau.eaufrance.fr/page/api-poisson

    It offers the 4 endpoints :
        - indicateurs,
        - observations,
        - operations,
        - stations
    """
    def __init__(self):

        base_url = "https://hubeau.eaufrance.fr/api/v1/etat_piscicole"
        self.clients = {
                "indicateurs": Hubeau(base_url=base_url, suffix="indicateurs", begin_time_field="date_operation_min", end_time_field="date_operation_max"),
                "observations": Hubeau(base_url=base_url, suffix="observations", begin_time_field="date_operation_min", end_time_field="date_operation_max"),
                "operations": Hubeau(base_url=base_url, suffix="operations", begin_time_field="date_operation_min", end_time_field="date_operation_max"),
                "stations": Hubeau(base_url=base_url, suffix="stations", begin_time_field="date_operation_min", end_time_field="date_operation_max")
        }
                
        for k, v in self.clients.items():
            setattr(self, k, define_client_api(v))


class Ecoulement:
    """
    Interface to the Hubeau API for Ecoulement des cours d'eau

    https://hubeau.eaufrance.fr/page/api-ecoulement

    It offers the 4 endpoints :
        - stations
        - observations,
        - campagnes,
    """
    def __init__(self):

        base_url = "https://hubeau.eaufrance.fr/api/v1/ecoulement"
        self.clients = {
                "stations": Hubeau(base_url=base_url, suffix="stations", begin_time_field="date_observation_min", end_time_field="date_observation_max"),
                "observations": Hubeau(base_url=base_url, suffix="observations", begin_time_field="date_observation_min", end_time_field="date_observation_max"),
                "campagnes": Hubeau(base_url=base_url, suffix="campagnes", begin_time_field="date_campagne_min", end_time_field="date_campagne_max"),
        }
                
        for k, v in self.clients.items():
            setattr(self, k, define_client_api(v))

def carte_donnee():

    ecoulement = Ecoulement()
    ecoulement.stations(year=2024, code_region=[75], size=5)
    return


if __name__ == "__main__" :
    carte_donnee()