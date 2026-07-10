#!/bin/bash

# Ensure verifier directory exists
mkdir -p /logs/verifier

# Run pytest with JSON reporting to the mandated verifier logs folder
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA

# Write reward based on test execution
if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0