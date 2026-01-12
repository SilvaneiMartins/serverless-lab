#!/usr/bin/env bash
set -euo pipefail

# Dummy creds (AWS CLI exige, mesmo local)
export AWS_ACCESS_KEY_ID=test
export AWS_SECRET_ACCESS_KEY=test
export AWS_DEFAULT_REGION=us-east-1

TABLE_NAME="${1:-items}"

aws dynamodb create-table \
  --table-name "$TABLE_NAME" \
  --attribute-definitions AttributeName=pk,AttributeType=S \
  --key-schema AttributeName=pk,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --endpoint-url http://localhost:8000 \
  2>/dev/null || true

echo "OK: table '$TABLE_NAME' pronta em DynamoDB Local."
