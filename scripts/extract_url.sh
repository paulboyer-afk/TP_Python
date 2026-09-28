#!/bin/bash

awk '/https:\/\/.*\.jp2/ { print $2 }'
