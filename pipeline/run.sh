#!/bin/bash

JSON_FILE="/app/pipeline/sample_eventsbe42122.json"

if [ ! -f "$JSON_FILE" ]; then
    echo "Error: sample_eventsbe42122.json missing inside pipeline folder!"
    exit 1
fi

echo "Streaming structured retail data events line-by-line into live ingestion endpoint..."

# Ek-ek line ko read karke direct API par push karne ka loop
while IFS= read -r line || [ -n "$line" ]; do
    # Agar line khali nahi hai, toh use array format me wrap karke bhejein
    if [ ! -z "$line" ]; then
        curl -s -X 'POST' \
          'http://localhost:8000/events/ingest' \
          -H 'accept: application/json' \
          -H 'Content-Type: application/json' \
          -d "[$line]"
    fi
done < "$JSON_FILE"

echo ""
echo "Stream ingestion sequence complete successfully."