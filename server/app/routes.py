from flask import Blueprint;
from flask import request
from app.factory import create_patient_service

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def home():
    return "Hello"


@main_bp.route('/api/data')
def get_data():
        # 1. Read single string parameters (returns None if missing)
    first_name:str|None = request.args.get('first_name')
    last_name:str|None = request.args.get('last_name')
    state:str|None = request.args.get('state')
    genes: list[str] = request.args.getlist('genes')
    diagnosis: list[str] = request.args.getlist('diagnosis')

    patient_service = create_patient_service()
    return patient_service.search(
        first_name=first_name,
        last_name=last_name,
        state=state,
        dignosis=diagnosis,
        genes=genes
    )