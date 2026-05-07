import re
from typing import List

class Chunker:
    """Splits text into smaller chunks for embedding."""
    
    @staticmethod
    def chunk_text(text: str, chunk_size: int = 500, chunk_overlap: int = 50) -> List[str]:
        """
        Splits text into chunks of approximately `chunk_size` characters, 
        with `chunk_overlap` characters overlapping.
        """
        # Clean up whitespace slightly
        text = re.sub(r'\s+', ' ', text).strip()
        
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = min(start + chunk_size, text_length)
            
            # Try to avoid splitting in the middle of a word if possible
            if end < text_length and text[end] != ' ' and text[end-1] != ' ':
                # Find the last space within the chunk
                last_space = text.rfind(' ', start, end)
                if last_space != -1 and last_space > start:
                    end = last_space
                    
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
                
            start = end - chunk_overlap
            
            # Prevent infinite loop if overlap is too large
            if start <= 0 or end >= text_length:
                start = end
                
        return chunks
