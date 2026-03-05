import json
import os

class ServiceRegistry:
    def __init__(self):
        data_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'services.json')
        with open(data_path) as f:
            self.data = json.load(f)

    def list_all(self):
        return [{'name': s['name'], 'team': s['team']} for s in self.data['services']]

    def find(self, name):
        for s in self.data['services']:
            if s['name'].lower() == name.lower():
                return s
        return None

    def get_vendors(self, severity):
        return self.data.get('vendors', {}).get(severity, [])
