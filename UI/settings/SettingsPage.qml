import QtQuick 2.12
import QtQuick.Controls 2.12
import QtQuick.Layouts 1.12

Page {
    id: root

    property var categories: []
    property string selectedCategoryId: categories.length > 0 ? categories[0].id : ""
    property string searchText: ""
    property string statusMessage: "الكتالوج للعرض فقط؛ تنفيذ إعدادات الجهاز يحتاج ربط Platform Bridge."
    property bool platformBridgeAvailable: false

    signal settingRequested(string settingId)

    LayoutMirroring.enabled: true
    LayoutMirroring.childrenInherit: true

    background: Rectangle { color: "#0B1220" }

    function activeCategory() {
        for (var i = 0; i < categories.length; ++i) {
            if (categories[i].id === selectedCategoryId)
                return categories[i]
        }
        return null
    }

    function visibleItems() {
        var category = activeCategory()
        if (!category || !category.items)
            return []
        var term = searchText.trim().toLowerCase()
        if (term.length === 0)
            return category.items
        return category.items.filter(function(item) {
            return String(item.title).toLowerCase().indexOf(term) !== -1
                || String(item.id).toLowerCase().indexOf(term) !== -1
                || String(item.capability).toLowerCase().indexOf(term) !== -1
        })
    }

    header: ToolBar {
        background: Rectangle { color: "#111C2E" }
        contentItem: RowLayout {
            spacing: 12
            Label {
                text: "إعدادات SUPY"
                color: "#F8FAFC"
                font.pixelSize: 21
                font.bold: true
                Layout.fillWidth: true
                horizontalAlignment: Text.AlignRight
            }
            Label {
                text: "SUPY OS"
                color: "#72C7F2"
                font.pixelSize: 12
                font.bold: true
            }
        }
    }

    ScrollView {
        anchors.fill: parent
        clip: true

        ColumnLayout {
            width: parent.width
            spacing: 18

            Rectangle {
                Layout.fillWidth: true
                Layout.margins: 16
                radius: 18
                color: "#14243A"
                border.color: "#24415F"
                implicitHeight: intro.implicitHeight + 32

                ColumnLayout {
                    id: intro
                    anchors.fill: parent
                    anchors.margins: 16
                    spacing: 6
                    Label {
                        text: "تحكم أوضح. خصوصية أقوى."
                        color: "#FFFFFF"
                        font.pixelSize: 20
                        font.bold: true
                    }
                    Label {
                        Layout.fillWidth: true
                        text: "مركز إعدادات موحد للهاتف والتابلت، بواجهة عربية ودعم قابل للتوسّع."
                        color: "#B8C7D9"
                        wrapMode: Text.WordWrap
                    }
                }
            }

            TextField {
                id: search
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                placeholderText: "ابحث عن إعداد..."
                text: root.searchText
                onTextChanged: root.searchText = text
                color: "#FFFFFF"
                placeholderTextColor: "#91A4BA"
                background: Rectangle {
                    radius: 12
                    color: "#14243A"
                    border.color: "#31506F"
                }
            }

            Label {
                Layout.leftMargin: 16
                text: "الأقسام"
                color: "#E2E8F0"
                font.pixelSize: 17
                font.bold: true
            }

            Flow {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                spacing: 8
                Repeater {
                    model: root.categories
                    delegate: Button {
                        property var categoryData: modelData
                        text: categoryData.title
                        checkable: true
                        checked: categoryData.id === root.selectedCategoryId
                        onClicked: root.selectedCategoryId = categoryData.id
                        contentItem: Label {
                            text: parent.text
                            color: parent.checked ? "#071522" : "#D7E4F2"
                            font.bold: parent.checked
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }
                        background: Rectangle {
                            radius: 10
                            color: parent.checked ? "#72C7F2" : "#172A40"
                            border.color: parent.checked ? "#72C7F2" : "#35516E"
                        }
                    }
                }
            }

            Label {
                Layout.leftMargin: 16
                text: root.activeCategory() ? root.activeCategory().title : "الإعدادات"
                color: "#E2E8F0"
                font.pixelSize: 17
                font.bold: true
            }

            Repeater {
                model: root.visibleItems()
                delegate: ItemDelegate {
                    property var settingData: modelData
                    Layout.fillWidth: true
                    Layout.leftMargin: 16
                    Layout.rightMargin: 16
                    onClicked: {
                        root.statusMessage = root.platformBridgeAvailable
                            ? "تم إرسال طلب فتح الإعداد إلى طبقة المنصة."
                            : "هذا العنصر جاهز للربط، لكن Platform Bridge غير متصل بعد."
                        root.settingRequested(settingData.id)
                    }
                    contentItem: RowLayout {
                        spacing: 12
                        ColumnLayout {
                            Layout.fillWidth: true
                            spacing: 4
                            Label {
                                text: settingData.title
                                color: "#F1F5F9"
                                font.pixelSize: 15
                                font.bold: true
                            }
                            Label {
                                text: settingData.id + "  •  " + settingData.capability
                                color: "#91A4BA"
                                font.pixelSize: 11
                            }
                        }
                        Label {
                            text: settingData.sensitivity === "critical" ? "حساس" :
                                  settingData.sensitivity === "protected" ? "محمي" : "عادي"
                            color: settingData.sensitivity === "critical" ? "#FCA5A5" : "#9CCDE8"
                            font.pixelSize: 11
                        }
                        Label {
                            text: "‹"
                            color: "#72C7F2"
                            font.pixelSize: 24
                        }
                    }
                    background: Rectangle {
                        radius: 12
                        color: "#14243A"
                        border.color: "#243D58"
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                Layout.bottomMargin: 20
                radius: 12
                color: "#102B3A"
                border.color: "#24516A"
                implicitHeight: notice.implicitHeight + 24
                Label {
                    id: notice
                    anchors.fill: parent
                    anchors.margins: 12
                    text: root.statusMessage
                    color: "#A9D9F0"
                    wrapMode: Text.WordWrap
                    horizontalAlignment: Text.AlignRight
                }
            }
        }
    }
}
