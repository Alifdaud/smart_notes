from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, QLabel,
    QListWidget, QLineEdit, QTextEdit, QInputDialog,
    QHBoxLayout, QVBoxLayout
)

app = QApplication([])
notes = []

notes_win = QWidget()
notes_win.setWindowTitle('Smart Notes')
notes_win.resize(900, 600)

list_notes = QListWidget()
list_notes_label = QLabel('List of notes')

button_note_create = QPushButton('Create note')
button_note_del = QPushButton('Delete note')
button_note_save = QPushButton('Save note')

field_tag = QLineEdit()
field_tag.setPlaceholderText('Enter tag...')
field_text = QTextEdit()

button_tag_add = QPushButton('Add to note')
button_tag_del = QPushButton('Unpin from note')
button_tag_search = QPushButton('Search notes by tag')

list_tags = QListWidget()
list_tags_label = QLabel('List of tags')

# layout
layout_notes = QHBoxLayout()

col_1 = QVBoxLayout()
col_1.addWidget(field_text)

col_2 = QVBoxLayout()
col_2.addWidget(list_notes_label)
col_2.addWidget(list_notes)

row_1 = QHBoxLayout()
row_1.addWidget(button_note_create)
row_1.addWidget(button_note_del)

row_2 = QHBoxLayout()
row_2.addWidget(button_note_save)

col_2.addLayout(row_1)
col_2.addLayout(row_2)

col_2.addWidget(list_tags_label)
col_2.addWidget(list_tags)
col_2.addWidget(field_tag)

row_3 = QHBoxLayout()
row_3.addWidget(button_tag_add)
row_3.addWidget(button_tag_del)

row_4 = QHBoxLayout()
row_4.addWidget(button_tag_search)

col_2.addLayout(row_3)
col_2.addLayout(row_4)

layout_notes.addLayout(col_1, stretch=2)
layout_notes.addLayout(col_2, stretch=1)

notes_win.setLayout(layout_notes)

def get_selected_note():
    if not list_notes.selectedItems():
        return None
    key = list_notes.selectedItems()[0].text()
    for note in notes:
        if note[0] == key:
            return note
    return None


def show_note():
    note = get_selected_note()
    if not note:
        return

    field_text.setText(note[1])
    list_tags.clear()
    list_tags.addItems(note[2])


def add_note():
    note_name, ok = QInputDialog.getText(notes_win, "Add note", "Note name:")
    if ok and note_name.strip():
        note = [note_name, '', []]
        notes.append(note)
        list_notes.addItem(note_name)

        field_text.clear()
        list_tags.clear()


def del_note():
    note = get_selected_note()
    if not note:
        return

    notes.remove(note)

    list_notes.clear()
    list_tags.clear()
    field_text.clear()

    for n in notes:
        list_notes.addItem(n[0])


def save_note():
    note = get_selected_note()
    if not note:
        print("Select note first!")
        return

    note[1] = field_text.toPlainText()

    index = notes.index(note)
    with open(str(index) + ".txt", "w", encoding='utf-8') as file:
        file.write(note[0] + '\n')
        file.write(note[1] + '\n')
        file.write(' '.join(note[2]) + '\n')


def add_tag():
    note = get_selected_note()
    if not note:
        print("Select note first!")
        return

    tag = field_tag.text().strip()
    if not tag:
        return

    if tag not in note[2]:
        note[2].append(tag)

    field_tag.clear()
    show_note()


def del_tag():
    note = get_selected_note()
    if not note or not list_tags.selectedItems():
        return

    tag = list_tags.selectedItems()[0].text()
    if tag in note[2]:
        note[2].remove(tag)

    show_note()


def search_tag():
    tag = field_tag.text().strip()
    if not tag:
        return

    if button_tag_search.text() == "Search notes by tag":
        list_notes.clear()

        for note in notes:
            if tag in note[2]:
                list_notes.addItem(note[0])

        button_tag_search.setText("Reset search")
    else:
        list_notes.clear()
        for note in notes:
            list_notes.addItem(note[0])

        button_tag_search.setText("Search notes by tag")
        field_tag.clear()

list_notes.itemClicked.connect(show_note)

button_note_create.clicked.connect(add_note)
button_note_del.clicked.connect(del_note)
button_note_save.clicked.connect(save_note)

button_tag_add.clicked.connect(add_tag)
button_tag_del.clicked.connect(del_tag)
button_tag_search.clicked.connect(search_tag)

name = 0

while True:
    filename = str(name) + ".txt"
    try:
        with open(filename, "r", encoding='utf-8') as file:
            lines = file.readlines()

            if len(lines) >= 3:
                title = lines[0].strip()
                text = lines[1].strip()
                tags = lines[2].strip().split()
 
                notes.append([title, text, tags])
        name += 1

    except IOError:
        break

for note in notes:
    list_notes.addItem(note[0])

notes_win.show()
app.exec_()