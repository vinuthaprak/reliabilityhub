from flask import Blueprint, jsonify, request
from .service_registry import ServiceRegistry
from .ai_agent import AIAgent

main = Blueprint('main', __name__)
registry = ServiceRegistry()
agent = AIAgent()

@main.route('/api/services', methods=['GET'])
def list_services():
    return jsonify(registry.list_all())

@main.route('/api/services/<name>', methods=['GET'])
def get_service(name):
    service = registry.find(name)
    if not service:
        return jsonify({'error': 'Service not found'}), 404
    return jsonify(service)

@main.route('/api/resolve', methods=['POST'])
def resolve():
    data = request.json
    service_name = data.get('service')
    issue = data.get('issue')
    service = registry.find(service_name)
    suggestion = agent.suggest_resolution(service, issue)
    return jsonify({'suggestion': suggestion})

@main.route('/api/vendors', methods=['GET'])
def get_vendors():
    severity = request.args.get('severity', 'P1')
    return jsonify(registry.get_vendors(severity))
