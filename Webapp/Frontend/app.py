import sys
import streamlit as slt
from pathlib import Path
from typing import List
import time

sys.path.append("./CoreServices")
from CoreServices.ProcessDocument import ProcessDocument
from CoreServices.ProcessSearchResults import ProcessSearchResults

upload_dir = Path("Webapp/Uploads")

def setup_page() ->None:
    slt.set_page_config(
     page_title="Multiple File Uploader", page_icon="📤", layout="wide")
    slt.title("📤 Upload Your Multiple Files")

def ensure_upload_directory() ->None:
    upload_dir.mkdir(parents=True, exist_ok=True)
    
def file_uploader_ui():
    return slt.file_uploader(
        "Upload PDF file(s) only", type="pdf", accept_multiple_files=True)

def save_uploaded_files(uploaded_files) -> None:

    try:
        total = len(uploaded_files)
        progress = slt.progress(0)
        status = slt.empty()

        for i, f in enumerate(uploaded_files, start=1):
            status.write(f"Saving **{f.name}** ({i}/{total})...")
            (upload_dir / f.name).write_bytes(f.getbuffer())

            # Call the process function from ProcessDocument.py
            process_document = ProcessDocument()
            process_document.process()

            progress.progress(int(i / total * 100))
            time.sleep(0.05)  # optional: makes progress visible even for tiny files
            status.success(f"Processing of {total} file(s) successfully!")

            del process_document
            del uploaded_files[:]
    except Exception as e:
        slt.error(f"Error saving files: {e}")

def text_input_with_button() -> str:

    try:
        # Text box + button on the side
        c1, c2 = slt.columns([4, 1])
        with c1:
            user_text = slt.text_input("Enter a value", placeholder="Type something (e.g., What skills are needed...)")
        with c2:
            clicked = slt.button("Submit", use_container_width=True)
        if clicked:
            slt.session_state["last_submitted"] = user_text
            process_query = ProcessSearchResults(query=user_text, top_k=3)
            
            slt.text_area("output_text", value=str(process_query.process_query_results()))
            del process_query

        return slt.session_state.get("last_submitted", "")
    except Exception as e:
        slt.error(f"Error processing input: {e}")
        return ""

def auto_expanding_text_area() -> str:
    
    if "output_text" not in slt.session_state:
        slt.session_state["output_text"] = ""

    text = slt.session_state["output_text"]
    
    line_count = max(6, min(30, text.count("\n") + 1))
    dynamic_height = line_count * 22

    slt.session_state["output_text"] = slt.text_area(
        "Output (auto-expands as content grows)",
        value=text,
        height=dynamic_height
    )
    return slt.session_state["output_text"]

def main_func() -> None:

    setup_page()
    ensure_upload_directory()

    uploaded_files = file_uploader_ui()

    # Save uploaded files button + progress
    if uploaded_files:
        if slt.button("Save uploaded files", type="primary"):
            save_uploaded_files(uploaded_files)
    else:
        slt.caption("Upload files to enable saving.")

    slt.subheader("Text box + button (side-by-side)")
    submitted_value = text_input_with_button()

    if submitted_value:
        slt.info(f"Last submitted: **{submitted_value}**")
        if slt.button("Append submitted text to Output"):
            slt.session_state["output_text"] = (slt.session_state.get("output_text", "") + submitted_value + "\n")

if __name__ == "__main__":
    main_func()

    

    


