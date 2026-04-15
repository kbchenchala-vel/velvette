import logging
from elasticsearch import Elasticsearch

def setup_logger(app):
    es = Elasticsearch(app.config["ELASTIC_HOST"])

    class ElasticHandler(logging.Handler):
        def emit(self, record):
            log_entry = self.format(record)
            try:
                es.index(index="flask-logs", document={"message": log_entry})
            except Exception:
                pass

    handler = ElasticHandler()
    handler.setLevel(logging.INFO)

    app.logger.addHandler(handler)
