import polars as pl
import logging
from config import Config
from threading import Lock

logger = logging.getLogger(__name__)

# Thread-safe file operations
csv_lock = Lock()

class CSVService:
    """Handle all CSV operations with Polars"""
    
    @staticmethod
    def read_csv():
        """Read CSV file safely"""
        try:
            with csv_lock:
                df = pl.read_csv(Config.CSV_FILE_PATH)
                logger.info(f"Successfully read CSV with {len(df)} records")
                return df
        except FileNotFoundError:
            logger.error(f"CSV file not found at {Config.CSV_FILE_PATH}")
            raise
        except Exception as e:
            logger.error(f"Error reading CSV: {str(e)}")
            raise
    
    @staticmethod
    def get_character_by_id(character_id):
        """Get a single character by ID"""
        try:
            df = CSVService.read_csv()
        
            # Filter by ID
            result = df.filter(pl.col('id') == character_id)
        
            if len(result) == 0:
                logger.warning(f"Character with id={character_id} not found")
                return None
        
            logger.info(f"Retrieved character id={character_id}")
            return result.to_dicts()[0]
        except Exception as e:
            logger.error(f"Error getting character by id: {str(e)}")
            raise
    
    @staticmethod
    def write_csv(df):
        """Write DataFrame to CSV safely"""
        try:
            with csv_lock:
                df.write_csv(Config.CSV_FILE_PATH)
                logger.info(f"Successfully wrote {len(df)} records to CSV")
        except Exception as e:
            logger.error(f"Error writing CSV: {str(e)}")
            raise
    
    @staticmethod
    def get_all_characters(page=1, per_page=10):
        """Get paginated list of characters"""
        try:
            df = CSVService.read_csv()
            total = len(df)
            
            # Calculate pagination
            start = (page - 1) * per_page
            end = start + per_page
            
            # Get paginated data
            paginated_df = df.slice(start, per_page)
            
            return {
                'data': paginated_df.to_dicts(),
                'meta': {
                    'page': page,
                    'per_page': per_page,
                    'total': total,
                    'total_pages': (total + per_page - 1) // per_page
                }
            }
        except Exception as e:
            logger.error(f"Error getting characters: {str(e)}")
            raise
    
    @staticmethod
    def search_characters(first_name=None, last_name=None):
        """Search characters by first or last name"""
        try:
            df = CSVService.read_csv()
            
            if first_name:
                df = df.filter(pl.col('first_name').str.to_lowercase() == first_name.lower())
                logger.info(f"Search by first_name='{first_name}' returned {len(df)} results")
            elif last_name:
                df = df.filter(pl.col('last_name').str.to_lowercase() == last_name.lower())
                logger.info(f"Search by last_name='{last_name}' returned {len(df)} results")
            
            return df.to_dicts()
        except Exception as e:
            logger.error(f"Error searching characters: {str(e)}")
            raise
    
    @staticmethod
    def update_character(character_id, updates):
        """Update a character by ID"""
        try:
            df = CSVService.read_csv()
            
            # Check if character exists
            mask = df['id'] == character_id
            if not mask.any():
                logger.warning(f"Character with id={character_id} not found")
                return None
            
            # Update fields
            for key, value in updates.items():
                if key in df.columns and key != 'id':
                    df = df.with_columns(
                        pl.when(pl.col('id') == character_id)
                        .then(pl.lit(value))
                        .otherwise(pl.col(key))
                        .alias(key)
                    )
            
            # Write back to CSV
            CSVService.write_csv(df)
            logger.info(f"Updated character id={character_id}")
            
            # Return updated character
            updated = df.filter(pl.col('id') == character_id).to_dicts()[0]
            return updated
        except Exception as e:
            logger.error(f"Error updating character: {str(e)}")
            raise
    
    @staticmethod
    def delete_character(character_id):
        """Delete a character by ID"""
        try:
            df = CSVService.read_csv()
            
            # Check if character exists
            mask = df['id'] == character_id
            if not mask.any():
                logger.warning(f"Character with id={character_id} not found")
                return False
            
            # Remove character
            df = df.filter(pl.col('id') != character_id)
            
            # Write back to CSV
            CSVService.write_csv(df)
            logger.info(f"Deleted character id={character_id}")
            return True
        except Exception as e:
            logger.error(f"Error deleting character: {str(e)}")
            raise