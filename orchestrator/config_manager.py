import json
import os

class ConfigManager:
    def __init__(self, config_path="data/active_baits.json"):
        self.config_path = config_path
        self.default_baits = [
            {"path": "/media/customer_address/", "type": "magento", "severity": "high"},
            {"path": "/wp-login.php", "type": "wordpress", "severity": "medium"},
            {"path": "/cpanel", "type": "cpanel", "severity": "high"},
            {"path": "/whm", "type": "cpanel", "severity": "high"},
            {"path": "/phpmyadmin/", "type": "db_admin", "severity": "medium"},
            {"path": "/magento/index.php", "type": "magento", "severity": "high"}
        ]

    def generate_config(self, custom_baits=None):
        baits = custom_baits if custom_baits else self.default_baits
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, "w") as f:
            json.dump({"baits": baits}, f, indent=4)
        print(f"[*] Configuration generated at {self.config_path}")

if __name__ == "__main__":
    manager = ConfigManager()
    manager.generate_config()
