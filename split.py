from pypdf import PdfReader, PdfWriter

def split_pdf(input_path, output_path, start_page, end_page):
    """
    Extracts a range of pages from a PDF and saves them to a new file.
    
    Args:
        input_path (str): Path to the source PDF file.
        output_path (str): Path where the new PDF will be saved.
        start_page (int): The first page to include (1-based index).
        end_page (int): The last page to include (1-based index).
    """
    try:
        reader = PdfReader(input_path)
        writer = PdfWriter()
        
        total_pages = len(reader.pages)
        
        # Basic validation
        if start_page < 1 or start_page > total_pages:
            print(f"Error: Start page {start_page} is out of bounds (1-{total_pages}).")
            return
        if end_page < start_page or end_page > total_pages:
            print(f"Error: End page {end_page} is invalid.")
            return

        # Loop through the range. 
        # We subtract 1 from start_page because pypdf uses 0-based indexing.
        # We use end_page as the stop value because range() is exclusive at the end.
        for i in range(start_page - 1, end_page):
            writer.add_page(reader.pages[i])

        # Write the result to the output file
        with open(output_path, "wb") as output_file:
            writer.write(output_file)
            
        print(f"Successfully created '{output_path}' containing pages {start_page} to {end_page}.")

    except FileNotFoundError:
        print(f"Error: The file '{input_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example Usage:
# This will extract pages 2 through 5 (inclusive) from 'document.pdf'
# and save them to 'split_document.pdf'.
if __name__ == "__main__":
    # Replace these with your actual file paths
    source_file = "document.pdf"
    target_file = "split_document.pdf"
    
    split_pdf(source_file, target_file, 1, 242)
