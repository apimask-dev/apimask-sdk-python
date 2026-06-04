import os

from apimask import ApiMask

client = ApiMask(api_key=os.environ["APIMASK_API_KEY"])

# Phase 1: resource methods become available, e.g.:
# result = client.resume.analyze(resume_text="...")
