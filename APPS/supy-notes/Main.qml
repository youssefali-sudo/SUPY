import QtQuick 2.12
import QtQuick.Controls 2.12
import QtQuick.Layouts 1.12
import QtQuick.LocalStorage 2.0

ApplicationWindow {
    id: window
    visible: true
    width: 420
    height: 760
    minimumWidth: 320
    minimumHeight: 480
    title: qsTr("SUPY Notes")
    color: "#f4f6fa"

    property var database: null
    property var notes: []
    property int selectedId: -1

    function openDatabase() {
        database = LocalStorage.openDatabaseSync("SUPYNotes", "1.0",
            "Local notes stored on this device", 2 * 1024 * 1024)
        database.transaction(function(tx) {
            tx.executeSql("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, body TEXT NOT NULL, updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)")
        })
        reloadNotes()
    }
    function reloadNotes() {
        var loaded = []
        database.readTransaction(function(tx) {
            var rows = tx.executeSql("SELECT id,title,body FROM notes ORDER BY updated_at DESC,id DESC")
            for (var i = 0; i < rows.rows.length; ++i)
                loaded.push({id: rows.rows.item(i).id, title: rows.rows.item(i).title, body: rows.rows.item(i).body})
        })
        notes = loaded
    }
    function saveNote() {
        if (!database || noteTitle.text.trim().length === 0)
            return
        database.transaction(function(tx) {
            if (selectedId < 0)
                tx.executeSql("INSERT INTO notes(title,body,updated_at) VALUES(?,?,CURRENT_TIMESTAMP)", [noteTitle.text.trim(), noteBody.text])
            else
                tx.executeSql("UPDATE notes SET title=?,body=?,updated_at=CURRENT_TIMESTAMP WHERE id=?", [noteTitle.text.trim(), noteBody.text, selectedId])
        })
        clearEditor()
        reloadNotes()
    }
    function loadNote(note) {
        selectedId = note.id
        noteTitle.text = note.title
        noteBody.text = note.body
    }
    function clearEditor() {
        selectedId = -1
        noteTitle.text = ""
        noteBody.text = ""
    }
    function deleteNote() {
        if (selectedId < 0 || !database)
            return
        database.transaction(function(tx) {
            tx.executeSql("DELETE FROM notes WHERE id=?", [selectedId])
        })
        clearEditor()
        reloadNotes()
    }
    Component.onCompleted: openDatabase()

    header: ToolBar {
        background: Rectangle { color: "#101b35" }
        RowLayout {
            anchors.fill: parent
            Label {
                text: "SUPY Notes"
                color: "white"
                font.pixelSize: 20
                font.bold: true
                Layout.leftMargin: 16
                Layout.fillWidth: true
            }
            ToolButton {
                text: qsTr("جديد")
                contentItem: Label { text: parent.text; color: "white" }
                onClicked: clearEditor()
            }
        }
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 16
        spacing: 10
        TextField {
            id: noteTitle
            Layout.fillWidth: true
            placeholderText: qsTr("عنوان الملاحظة")
        }
        TextArea {
            id: noteBody
            Layout.fillWidth: true
            Layout.fillHeight: true
            placeholderText: qsTr("اكتب ملاحظتك هنا…")
            wrapMode: TextEdit.Wrap
            background: Rectangle { radius: 10; color: "white"; border.color: "#d9dfeb" }
        }
        RowLayout {
            Layout.fillWidth: true
            Button { text: qsTr("حفظ"); onClicked: saveNote() }
            Button { text: qsTr("حذف"); enabled: selectedId >= 0; onClicked: deleteNote() }
            Item { Layout.fillWidth: true }
            Label { text: qsTr("حفظ محلي"); color: "#526078" }
        }
        Label { text: qsTr("ملاحظاتي"); font.bold: true; font.pixelSize: 18 }
        ListView {
            Layout.fillWidth: true
            Layout.preferredHeight: 180
            clip: true
            model: notes
            delegate: ItemDelegate {
                width: ListView.view.width
                text: modelData.title
                onClicked: loadNote(modelData)
            }
        }
    }
}
