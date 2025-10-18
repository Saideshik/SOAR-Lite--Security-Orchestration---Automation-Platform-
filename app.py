from flask import Flask
from ui.routes import bp as ui_bp
from ingest.splunk_webhook import bp as splunk_bp
from ingest.generic_webhook import bp as generic_bp

app = Flask(__name__)
app.config["TEMPLATES_AUTO_RELOAD"] = True

app.register_blueprint(ui_bp)
app.register_blueprint(splunk_bp)
app.register_blueprint(generic_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
