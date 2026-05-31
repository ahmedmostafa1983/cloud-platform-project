# ------------------------------------
# Cloud Platform - Configuration Loader
# Centralized config management layer
# ------------------------------------

import os
import json


class ConfigLoader:
    """
    Loads configuration from environment variables
    and optionally from JSON config files.
    """

    def __init__(self):
        self.env = os.getenv("ENV", "dev")

    def get_env_config(self):
        """
        Load configuration from environment variables
        """

        config = {
            "ENV": self.env,
            "AWS_REGION": os.getenv("AWS_REGION", "us-east-1"),
            "S3_RAW_BUCKET": os.getenv("S3_RAW_BUCKET", "raw-bucket"),
            "S3_PROCESSED_BUCKET": os.getenv("S3_PROCESSED_BUCKET", "processed-bucket"),
            "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO")
        }

        return config

    def load_json_config(self, file_path):
        """
        Load configuration from JSON file (optional use case)
        """

        try:
            with open(file_path, "r") as file:
                config = json.load(file)

            return config

        except FileNotFoundError:
            print(f"Config file not found: {file_path}")
            return {}

        except json.JSONDecodeError:
            print("Invalid JSON format in config file")
            return {}

    def merge_configs(self, env_config, file_config):
        """
        Merge environment and file-based configurations
        Environment variables take priority
        """

        merged = file_config.copy()
        merged.update(env_config)

        return merged


# -----------------------------
# Example usage (local testing)
# -----------------------------
if __name__ == "__main__":

    loader = ConfigLoader()

    env_config = loader.get_env_config()
    print("Environment Config:", env_config)

    file_config = loader.load_json_config("config.json")
    print("File Config:", file_config)

    final_config = loader.merge_configs(env_config, file_config)
    print("Final Merged Config:", final_config)

