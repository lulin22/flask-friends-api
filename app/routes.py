from flask import Blueprint, request, jsonify
import logging
from app.services import CSVService
from config import Config

logger = logging.getLogger(__name__)

api = Blueprint('api', __name__)

@api.route('/characters', methods=['GET'])
def get_characters():
    """List all characters with pagination"""
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', Config.DEFAULT_PER_PAGE, type=int)
        
        # Validate pagination parameters
        if page < 1:
            return jsonify({'error': 'Page must be >= 1'}), 400
        if per_page < 1 or per_page > Config.MAX_PER_PAGE:
            return jsonify({'error': f'per_page must be between 1 and {Config.MAX_PER_PAGE}'}), 400
        
        result = CSVService.get_all_characters(page, per_page)
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error in get_characters: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500


@api.route('/characters/<int:character_id>', methods=['GET'])
def get_character(character_id):
    """Get a single character by ID"""
    try:
        character = CSVService.get_character_by_id(character_id)
        
        if character is None:
            return jsonify({'error': f'Character with id={character_id} not found'}), 404
        
        return jsonify({'data': character}), 200
    
    except Exception as e:
        logger.error(f"Error in get_character: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500


@api.route('/characters/search', methods=['GET'])
def search_characters():
    """Search characters by first or last name"""
    try:
        first_name = request.args.get('first_name')
        last_name = request.args.get('last_name')
        
        # Validate search parameters
        if not first_name and not last_name:
            return jsonify({'error': 'Either first_name or last_name parameter required'}), 400
        
        if first_name and last_name:
            return jsonify({'error': 'Provide only one parameter: first_name or last_name'}), 400
        
        results = CSVService.search_characters(first_name, last_name)
        return jsonify({'data': results, 'count': len(results)}), 200
    
    except Exception as e:
        logger.error(f"Error in search_characters: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500


@api.route('/characters/<int:character_id>', methods=['PUT'])
def update_character(character_id):
    """Update a character by ID"""
    try:
        # Validate request has JSON content-type
        if not request.is_json:
            return jsonify({'error': 'Request body must be JSON'}), 400
        
        # Validate request body exists
        updates = request.get_json()
        if not updates:
            return jsonify({'error': 'Request body must be JSON'}), 400
        
        # Update character
        updated = CSVService.update_character(character_id, updates)
        
        if updated is None:
            return jsonify({'error': f'Character with id={character_id} not found'}), 404
        
        return jsonify({'message': 'Character updated successfully', 'data': updated}), 200
    
    except Exception as e:
        logger.error(f"Error in update_character: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500


@api.route('/characters/<int:character_id>', methods=['DELETE'])
def delete_character(character_id):
    """Delete a character by ID"""
    try:
        deleted = CSVService.delete_character(character_id)
        
        if not deleted:
            return jsonify({'error': f'Character with id={character_id} not found'}), 404
        
        return jsonify({'message': f'Character with id={character_id} deleted successfully'}), 200
    
    except Exception as e:
        logger.error(f"Error in delete_character: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500