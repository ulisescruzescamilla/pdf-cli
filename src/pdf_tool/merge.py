import pymupdf

def run(pdf_files, file_name="merged.pdf"):
    # open first pdf file
    temp_doc = pymupdf.open(pdf_files[0])
    try:
        # iterate list of files, starts from second file
        for index in range(1, len(pdf_files)):
            # merge rest of pdf files
            temp_doc.insert_file(pymupdf.open(pdf_files[index]))

        temp_doc.save(file_name)
        return file_name
    except Exception as e:
        print("Error occurred: ", e)
    finally:
        temp_doc.close()
