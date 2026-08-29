import streamlit as st
import re
import os
import shutil

# ============================================================
# CONFIGURATION
# ============================================================

DATA_FILE = "language_records.txt"
BACKUP_FILE = "language_records_backup.txt"

FIELDS = [
    "id",
    "word",
    "meaning",
    "language",
    "contributor",
    "status",
    "audio"
]

# ============================================================
# FILE FORMAT
# ============================================================
# Each record is stored as:
#
# id|word|meaning|language|contributor|status|audio
#
# Example:
# 1|mane|house|Kannada|Jasmin|Approved|house.mp3
# ============================================================


# ============================================================
# VALIDATION FUNCTIONS
# ============================================================

def validate_id(record_id):
    """Validate that ID contains only digits."""
    if not re.fullmatch(r"\d+", record_id):
        raise ValueError("ID must contain digits only.")
    return record_id


def validate_word(word):
    """Validate language word."""
    if not re.fullmatch(r"[A-Za-z ]+", word):
        raise ValueError(
            "Word must contain alphabets and spaces only."
        )
    return word.strip()


def validate_meaning(meaning):
    """Validate meaning."""
    if not meaning.strip():
        raise ValueError("Meaning cannot be empty.")
    return meaning.strip()


def validate_language(language):
    """Validate language name."""
    if not re.fullmatch(r"[A-Za-z ]+", language):
        raise ValueError(
            "Language must contain alphabets and spaces only."
        )
    return language.strip()


def validate_contributor(contributor):
    """Validate contributor name."""
    if not re.fullmatch(r"[A-Za-z ]+", contributor):
        raise ValueError(
            "Contributor name must contain alphabets and spaces only."
        )
    return contributor.strip()


def validate_status(status):
    """Validate status."""
    if status not in ["Pending", "Approved"]:
        raise ValueError(
            "Status must be Pending or Approved."
        )
    return status


# ============================================================
# RECORD CONVERSION FUNCTIONS
# ============================================================

def record_to_line(record):
    """Convert dictionary record into text-file format."""

    return (
        record["id"] + "|" +
        record["word"] + "|" +
        record["meaning"] + "|" +
        record["language"] + "|" +
        record["contributor"] + "|" +
        record["status"] + "|" +
        record["audio"] + "\n"
    )


def line_to_record(line):
    """Convert a text-file line into a dictionary."""

    parts = line.strip().split("|")

    if len(parts) != 7:
        return None

    return {
        "id": parts[0],
        "word": parts[1],
        "meaning": parts[2],
        "language": parts[3],
        "contributor": parts[4],
        "status": parts[5],
        "audio": parts[6]
    }


# ============================================================
# 1. CREATE FILE
# ============================================================

def create_file():
    """
    Create the data file using 'w' mode.
    'w' creates a new file or overwrites an existing file.
    """

    try:

        with open(DATA_FILE, "w") as file:

            header = (
                "id|word|meaning|language|"
                "contributor|status|audio\n"
            )

            file.write(header)

        return True, "Data file created successfully."

    except OSError as e:

        return False, f"Unable to create file: {e}"


# ============================================================
# 2. READ ALL RECORDS
# ============================================================

def read_records():
    """
    Read all records using 'r' mode.
    Demonstrates read(), readline() and readlines().
    """

    records = []

    try:

        with open(DATA_FILE, "r") as file:

            # tell() gives current file pointer position
            start_position = file.tell()

            # readline() reads the header
            header = file.readline()

            # readlines() reads remaining lines
            lines = file.readlines()

            # Demonstrate seek()
            file.seek(start_position)

            # Demonstrate read()
            complete_content = file.read()

        for line in lines:

            record = line_to_record(line)

            if record:
                records.append(record)

        return records

    except FileNotFoundError:

        return []

    except OSError:

        return []


# ============================================================
# 3. APPEND NEW RECORD
# ============================================================

def append_record(record):
    """
    Append a record using 'a' mode.
    """

    try:

        # Create file first if it does not exist
        if not os.path.exists(DATA_FILE):
            create_file()

        with open(DATA_FILE, "a") as file:

            file.write(
                record_to_line(record)
            )

        return True, "Record added successfully."

    except OSError as e:

        return False, f"Unable to append record: {e}"


# ============================================================
# 4. SEARCH RECORD
# ============================================================

def search_record(record_id):
    """
    Search for a record using its ID.
    """

    records = read_records()

    for record in records:

        if record["id"] == record_id:
            return record

    return None


# ============================================================
# 5. UPDATE RECORD
# ============================================================

def update_record(record_id, updated_record):
    """
    Update an existing record.

    Uses r+ mode to demonstrate reading and writing
    on the same file.
    """

    try:

        if not os.path.exists(DATA_FILE):

            return False, "Data file does not exist."

        # Read existing records
        records = read_records()

        found = False

        for i in range(len(records)):

            if records[i]["id"] == record_id:

                records[i] = updated_record
                found = True
                break

        if not found:

            return False, "Record not found."

        # Demonstrate r+ mode
        with open(DATA_FILE, "r+") as file:

            # Move to beginning
            file.seek(0)

            # Rewrite all records
            header = (
                "id|word|meaning|language|"
                "contributor|status|audio\n"
            )

            file.write(header)

            lines = []

            for record in records:

                lines.append(
                    record_to_line(record)
                )

            file.writelines(lines)

            # Remove old remaining content
            file.truncate()

        return True, "Record updated successfully."

    except OSError as e:

        return False, f"Unable to update record: {e}"


# ============================================================
# 6. DELETE RECORD
# ============================================================

def delete_record(record_id):
    """
    Delete a record by rewriting the file
    without the selected record.
    """

    try:

        records = read_records()

        new_records = []

        found = False

        for record in records:

            if record["id"] == record_id:

                found = True

            else:

                new_records.append(record)

        if not found:

            return False, "Record not found."

        with open(DATA_FILE, "w") as file:

            header = (
                "id|word|meaning|language|"
                "contributor|status|audio\n"
            )

            file.write(header)

            lines = []

            for record in new_records:

                lines.append(
                    record_to_line(record)
                )

            file.writelines(lines)

        return True, "Record deleted successfully."

    except OSError as e:

        return False, f"Unable to delete record: {e}"


# ============================================================
# 7. BACKUP FILE
# ============================================================

def backup_file():
    """
    Create a backup copy of the data file.
    """

    try:

        if not os.path.exists(DATA_FILE):

            return False, "Data file does not exist."

        # shutil.copy() creates a backup copy
        shutil.copy(
            DATA_FILE,
            BACKUP_FILE
        )

        return True, "Backup created successfully."

    except OSError as e:

        return False, f"Backup failed: {e}"


# ============================================================
# DEMONSTRATE w+ MODE
# ============================================================

def demonstrate_wplus():
    """
    Demonstrates w+ mode.

    w+ allows both reading and writing.
    The temporary file is not used as the main database.
    """

    temp_file = "file_mode_demo.txt"

    try:

        with open(temp_file, "w+") as file:

            file.write(
                "Language Preservation File Mode Demo\n"
            )

            file.seek(0)

            content = file.read()

        os.remove(temp_file)

        return content

    except OSError as e:

        return f"Error: {e}"


# ============================================================
# INITIALIZE FILE
# ============================================================

if not os.path.exists(DATA_FILE):

    create_file()


# ============================================================
# STREAMLIT CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Language Preservation System",
    page_icon="🌍",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: gray;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title("🌍 Language Preservation")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📝 Create File",
        "📖 View Records",
        "➕ Add Record",
        "🔍 Search Record",
        "✏️ Update Record",
        "🗑️ Delete Record",
        "💾 Backup File",
        "⚙️ File Handling Demo"
    ]
)


# ============================================================
# HOME
# ============================================================

if page == "🏠 Home":

    st.markdown(
        '<div class="title">'
        '🌍 Language Preservation Record System'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Text File Based Record Management Application'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.info(
        """
        This application maintains language preservation records
        using Python text file handling. Users can create, view,
        add, search, update, delete and backup language records.
        """
    )

    records = read_records()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Records",
        len(records)
    )

    approved = sum(
        1 for r in records
        if r["status"] == "Approved"
    )

    pending = sum(
        1 for r in records
        if r["status"] == "Pending"
    )

    languages = len(
        set(r["language"] for r in records)
    )

    col2.metric(
        "Approved",
        approved
    )

    col3.metric(
        "Pending",
        pending
    )

    col4.metric(
        "Languages",
        languages
    )

    st.divider()

    st.subheader("📌 Record Structure")

    st.write(
        """
        Every language record contains seven fields:
        
        **ID | Word | Meaning | Language | Contributor | Status | Audio**
        """
    )

    st.subheader("📂 File Used")

    st.code(DATA_FILE)

    if os.path.exists(BACKUP_FILE):

        st.success(
            "A backup file is currently available."
        )

    else:

        st.warning(
            "No backup has been created yet."
        )


# ============================================================
# CREATE FILE
# ============================================================

elif page == "📝 Create File":

    st.title("📝 Create Data File")

    st.warning(
        "Creating the file using 'w' mode will overwrite existing records."
    )

    if st.button("Create / Reset Data File"):

        success, message = create_file()

        if success:
            st.success(message)

        else:
            st.error(message)


# ============================================================
# VIEW RECORDS
# ============================================================

elif page == "📖 View Records":

    st.title("📖 All Language Records")

    records = read_records()

    if not records:

        st.warning(
            "No records available."
        )

    else:

        for record in records:

            with st.expander(
                f"{record['id']} - "
                f"{record['word']}"
            ):

                col1, col2 = st.columns(2)

                with col1:

                    st.write(
                        "**ID:**",
                        record["id"]
                    )

                    st.write(
                        "**Word:**",
                        record["word"]
                    )

                    st.write(
                        "**Meaning:**",
                        record["meaning"]
                    )

                    st.write(
                        "**Language:**",
                        record["language"]
                    )

                with col2:

                    st.write(
                        "**Contributor:**",
                        record["contributor"]
                    )

                    st.write(
                        "**Status:**",
                        record["status"]
                    )

                    st.write(
                        "**Audio:**",
                        record["audio"]
                    )

        st.divider()

        st.subheader("Raw Text File")

        try:

            with open(DATA_FILE, "r") as file:

                content = file.read()

            st.code(content)

        except OSError as e:

            st.error(
                f"Unable to read file: {e}"
            )


# ============================================================
# ADD RECORD
# ============================================================

elif page == "➕ Add Record":

    st.title("➕ Add Language Record")

    with st.form("add_record"):

        col1, col2 = st.columns(2)

        with col1:

            record_id = st.text_input(
                "Record ID"
            )

            word = st.text_input(
                "Word"
            )

            meaning = st.text_input(
                "Meaning"
            )

            language = st.text_input(
                "Language"
            )

        with col2:

            contributor = st.text_input(
                "Contributor"
            )

            status = st.selectbox(
                "Status",
                [
                    "Pending",
                    "Approved"
                ]
            )

            audio = st.text_input(
                "Audio Filename"
            )

        submitted = st.form_submit_button(
            "Add Record"
        )

    if submitted:

        try:

            record_id = validate_id(
                record_id.strip()
            )

            word = validate_word(
                word.strip()
            )

            meaning = validate_meaning(
                meaning
            )

            language = validate_language(
                language.strip()
            )

            contributor = validate_contributor(
                contributor.strip()
            )

            status = validate_status(
                status
            )

            if search_record(record_id):

                raise ValueError(
                    "Record ID already exists."
                )

            record = {

                "id": record_id,

                "word": word,

                "meaning": meaning,

                "language": language,

                "contributor": contributor,

                "status": status,

                "audio": audio.strip()

            }

            success, message = append_record(
                record
            )

            if success:

                st.success(message)

            else:

                st.error(message)

        except ValueError as e:

            st.error(
                f"Validation Error: {e}"
            )

        except Exception as e:

            st.error(
                f"Unexpected error: {e}"
            )


# ============================================================
# SEARCH RECORD
# ============================================================

elif page == "🔍 Search Record":

    st.title("🔍 Search Language Record")

    record_id = st.text_input(
        "Enter Record ID"
    )

    if st.button("Search"):

        try:

            record_id = validate_id(
                record_id.strip()
            )

            record = search_record(
                record_id
            )

            if record:

                st.success(
                    "Record found."
                )

                col1, col2 = st.columns(2)

                with col1:

                    st.write(
                        "**ID:**",
                        record["id"]
                    )

                    st.write(
                        "**Word:**",
                        record["word"]
                    )

                    st.write(
                        "**Meaning:**",
                        record["meaning"]
                    )

                    st.write(
                        "**Language:**",
                        record["language"]
                    )

                with col2:

                    st.write(
                        "**Contributor:**",
                        record["contributor"]
                    )

                    st.write(
                        "**Status:**",
                        record["status"]
                    )

                    st.write(
                        "**Audio:**",
                        record["audio"]
                    )

            else:

                st.warning(
                    "No record found with this ID."
                )

        except ValueError as e:

            st.error(
                str(e)
            )


# ============================================================
# UPDATE RECORD
# ============================================================

elif page == "✏️ Update Record":

    st.title("✏️ Update Language Record")

    record_id = st.text_input(
        "Enter ID of record to update"
    )

    if st.button("Load Record"):

        try:

            record_id = validate_id(
                record_id.strip()
            )

            record = search_record(
                record_id
            )

            if not record:

                st.error(
                    "Record not found."
                )

            else:

                st.session_state["edit_record"] = record

                st.success(
                    "Record loaded successfully."
                )

        except ValueError as e:

            st.error(
                str(e)
            )

    if "edit_record" in st.session_state:

        record = st.session_state["edit_record"]

        st.divider()

        st.subheader("Edit Details")

        with st.form("update_form"):

            word = st.text_input(
                "Word",
                value=record["word"]
            )

            meaning = st.text_input(
                "Meaning",
                value=record["meaning"]
            )

            language = st.text_input(
                "Language",
                value=record["language"]
            )

            contributor = st.text_input(
                "Contributor",
                value=record["contributor"]
            )

            status = st.selectbox(
                "Status",
                [
                    "Pending",
                    "Approved"
                ],
                index=(
                    0
                    if record["status"] == "Pending"
                    else 1
                )
            )

            audio = st.text_input(
                "Audio",
                value=record["audio"]
            )

            update_button = st.form_submit_button(
                "Update Record"
            )

        if update_button:

            try:

                word = validate_word(
                    word.strip()
                )

                meaning = validate_meaning(
                    meaning
                )

                language = validate_language(
                    language.strip()
                )

                contributor = validate_contributor(
                    contributor.strip()
                )

                status = validate_status(
                    status
                )

                updated = {

                    "id": record["id"],

                    "word": word,

                    "meaning": meaning,

                    "language": language,

                    "contributor": contributor,

                    "status": status,

                    "audio": audio.strip()

                }

                success, message = update_record(
                    record["id"],
                    updated
                )

                if success:

                    st.success(message)

                    del st.session_state["edit_record"]

                else:

                    st.error(message)

            except ValueError as e:

                st.error(
                    f"Validation Error: {e}"
                )


# ============================================================
# DELETE RECORD
# ============================================================

elif page == "🗑️ Delete Record":

    st.title("🗑️ Delete Language Record")

    record_id = st.text_input(
        "Enter Record ID"
    )

    record = None

    if record_id:

        try:

            validate_id(
                record_id.strip()
            )

            record = search_record(
                record_id.strip()
            )

            if record:

                st.warning(
                    f"You are about to delete "
                    f"'{record['word']}'."
                )

                st.write(
                    "**Meaning:**",
                    record["meaning"]
                )

                st.write(
                    "**Language:**",
                    record["language"]
                )

            else:

                st.info(
                    "No record found."
                )

        except ValueError as e:

            st.error(
                str(e)
            )

    if record:

        confirm = st.checkbox(
            "I confirm that I want to delete this record."
        )

        if st.button(
            "Delete Record",
            disabled=not confirm
        ):

            success, message = delete_record(
                record_id.strip()
            )

            if success:

                st.success(message)

            else:

                st.error(message)


# ============================================================
# BACKUP FILE
# ============================================================

elif page == "💾 Backup File":

    st.title("💾 Backup Data")

    if os.path.exists(DATA_FILE):

        file_size = os.path.getsize(
            DATA_FILE
        )

        st.write(
            f"Current file size: {file_size} bytes"
        )

    else:

        st.warning(
            "Data file does not exist."
        )

    if st.button(
        "Create Backup"
    ):

        success, message = backup_file()

        if success:

            st.success(message)

            st.info(
                f"Backup saved as `{BACKUP_FILE}`"
            )

        else:

            st.error(message)

    if os.path.exists(BACKUP_FILE):

        st.divider()

        st.subheader(
            "Backup File Preview"
        )

        try:

            with open(
                BACKUP_FILE,
                "r"
            ) as file:

                backup_content = file.read()

            st.code(
                backup_content
            )

        except OSError as e:

            st.error(
                str(e)
            )


# ============================================================
# FILE HANDLING DEMONSTRATION
# ============================================================

elif page == "⚙️ File Handling Demo":

    st.title("⚙️ File Handling Demonstration")

    st.info(
        """
        This section demonstrates the different file-opening modes
        and file-handling methods required for the assignment.
        """
    )

    st.subheader("1. File Opening Modes")

    st.markdown(
        """
        **w** → Creates/overwrites a file.

        **r** → Reads an existing file.

        **a** → Appends data to the end of a file.

        **r+** → Reads and writes an existing file.

        **w+** → Reads and writes while creating/overwriting a file.
        """
    )

    st.subheader("2. Methods Demonstrated")

    st.code(
        """
read()
readline()
readlines()
write()
writelines()
seek()
tell()
close()
        """
    )

    st.subheader("3. Current File Pointer")

    try:

        with open(
            DATA_FILE,
            "r"
        ) as file:

            position1 = file.tell()

            first_line = file.readline()

            position2 = file.tell()

            file.seek(0)

            position3 = file.tell()

            remaining = file.read()

            # Explicit close demonstration
            file.close()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Initial Position",
            position1
        )

        col2.metric(
            "After readline()",
            position2
        )

        col3.metric(
            "After seek(0)",
            position3
        )

        st.write(
            "**First line read using readline():**"
        )

        st.code(first_line)

        st.write(
            "**Remaining content read using read():**"
        )

        st.code(remaining)

    except OSError as e:

        st.error(
            f"File error: {e}"
        )

    st.subheader("4. w+ Mode Demonstration")

    if st.button(
        "Run w+ Demonstration"
    ):

        result = demonstrate_wplus()

        st.success(
            "w+ demonstration completed."
        )

        st.code(result)

    st.subheader("5. Current Data File")

    try:

        with open(
            DATA_FILE,
            "r"
        ) as file:

            lines = file.readlines()

        st.write(
            f"Total lines: {len(lines)}"
        )

        st.code(
            "".join(lines)
        )

    except OSError as e:

        st.error(
            str(e)
        )