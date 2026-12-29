# Copyright (c) 2019 - present AppSeed.us
import os

bind = "0.0.0.0:5005"
workers = int(os.getenv("WEB_CONCURRENCY", "1"))
accesslog = "-"
loglevel = "info"
capture_output = True
