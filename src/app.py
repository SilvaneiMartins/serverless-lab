from aws_lambda_powertools import Logger
from aws_lambda_powertools.event_handler import APIGatewayHttpResolver
from aws_lambda_powertools.utilities.typing import LambdaContext

from routes.items import router as items_router

logger = Logger()
app = APIGatewayHttpResolver()
app.include_router(items_router)

@logger.inject_lambda_context(log_event=True)
def lambda_handler(event: dict, context: LambdaContext):
    return app.resolve(event, context)
