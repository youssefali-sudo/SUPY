import QtQuick 2.12
import QtQuick.Controls 2.12
import QtQuick.Layouts 1.12

Page {
    id: root

    // Data is injected by a future unprivileged platform bridge.
    // Empty defaults are intentional: never fabricate installed applications.
    property var sourceApps: []
    property var installedApps: []
    property bool inventoryBridgeAvailable: false
    property int selectedTab: 0
    property string searchText: ""

    LayoutMirroring.enabled: true
    LayoutMirroring.childrenInherit: true
    background: Rectangle { color: "#0B1220" }

    function filteredItems() {
        var items = selectedTab === 1 ? sourceApps :
                    selectedTab === 2 ? installedApps :
                    sourceApps.concat(installedApps)
        var term = searchText.trim().toLowerCase()
        if (!term.length)
            return items
        return items.filter(function(item) {
            var id = item.app_id !== undefined ? item.app_id : item.name
            var title = item.title !== undefined ? item.title :
                        (item.name && item.name.en ? item.name.en : item.name)
            return String(title).toLowerCase().indexOf(term) !== -1
                || String(id).toLowerCase().indexOf(term) !== -1
        })
    }

    header: ToolBar {
        background: Rectangle { color: "#111C2E" }
        RowLayout {
            anchors.fill: parent
            spacing: 10
            Label {
                text: "مدير التطبيقات"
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
            spacing: 14

            Rectangle {
                Layout.fillWidth: true
                Layout.margins: 16
                radius: 18
                color: "#14243A"
                border.color: "#24415F"
                implicitHeight: overview.implicitHeight + 28
                ColumnLayout {
                    id: overview
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 5
                    Label {
                        text: "تطبيقاتك في مكان واحد"
                        color: "#FFFFFF"
                        font.pixelSize: 19
                        font.bold: true
                    }
                    Label {
                        Layout.fillWidth: true
                        text: "استعراض آمن لمصادر التطبيقات وقائمة التطبيقات المثبّتة عند توفر جسر النظام."
                        color: "#B8C7D9"
                        wrapMode: Text.WordWrap
                    }
                    RowLayout {
                        Layout.fillWidth: true
                        spacing: 8
                        Label {
                            text: "المصادر: " + sourceApps.length
                            color: "#9CCDE8"
                            font.bold: true
                        }
                        Label {
                            text: "المثبّتة: " + (inventoryBridgeAvailable ? installedApps.length : "غير متاحة")
                            color: "#9CCDE8"
                            font.bold: true
                        }
                    }
                }
            }

            TextField {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                placeholderText: "ابحث باسم التطبيق أو المعرّف..."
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

            RowLayout {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                spacing: 7
                Repeater {
                    model: [
                        { label: "الكل", value: 0 },
                        { label: "ملفات المصدر", value: 1 },
                        { label: "المثبّتة", value: 2 }
                    ]
                    delegate: Button {
                        text: modelData.label
                        checkable: true
                        checked: root.selectedTab === modelData.value
                        onClicked: root.selectedTab = modelData.value
                        Layout.fillWidth: true
                        contentItem: Label {
                            text: parent.text
                            color: parent.checked ? "#071522" : "#D7E4F2"
                            font.pixelSize: 12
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

            Rectangle {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                radius: 12
                color: "#102B3A"
                border.color: "#24516A"
                implicitHeight: bridgeNotice.implicitHeight + 22
                Label {
                    id: bridgeNotice
                    anchors.fill: parent
                    anchors.margins: 11
                    text: root.inventoryBridgeAvailable
                        ? "مصدر الجرد متصل. البيانات المعروضة تعتمد على ما يقدمه جسر النظام."
                        : "جسر النظام غير متصل: قائمة التطبيقات المثبّتة غير متاحة حاليًا. لن نعرض تطبيقات وهمية."
                    color: "#A9D9F0"
                    wrapMode: Text.WordWrap
                    horizontalAlignment: Text.AlignRight
                }
            }

            Repeater {
                model: root.filteredItems()
                delegate: Rectangle {
                    property var app: modelData
                    Layout.fillWidth: true
                    Layout.leftMargin: 16
                    Layout.rightMargin: 16
                    radius: 14
                    color: "#14243A"
                    border.color: "#243D58"
                    implicitHeight: appDetails.implicitHeight + 26
                    ColumnLayout {
                        id: appDetails
                        anchors.fill: parent
                        anchors.margins: 13
                        spacing: 6
                        RowLayout {
                            Layout.fillWidth: true
                            Label {
                                text: app.title !== undefined ? app.title :
                                      (app.name && app.name.ar ? app.name.ar :
                                      (app.name && app.name.en ? app.name.en : app.name))
                                color: "#F1F5F9"
                                font.pixelSize: 16
                                font.bold: true
                                Layout.fillWidth: true
                                elide: Text.ElideRight
                            }
                            Label {
                                text: app.status === "blocked" ? "محظور" :
                                      (app.app_id !== undefined ? "مصدر" : "مثبّت")
                                color: app.status === "blocked" ? "#FCA5A5" : "#9CCDE8"
                                font.pixelSize: 11
                            }
                        }
                        Label {
                            Layout.fillWidth: true
                            text: (app.app_id !== undefined ? app.app_id : app.name)
                                  + "  •  " + (app.version || "—")
                            color: "#91A4BA"
                            font.pixelSize: 11
                            wrapMode: Text.WrapAnywhere
                        }
                        Label {
                            Layout.fillWidth: true
                            visible: app.declared_permissions !== undefined
                            text: "الصلاحيات المعلنة: " +
                                  (app.declared_permissions ? app.declared_permissions.length : 0)
                                  + " — ليست منحًا فعلية"
                            color: "#A9D9F0"
                            font.pixelSize: 11
                            wrapMode: Text.WordWrap
                        }
                        Label {
                            Layout.fillWidth: true
                            visible: app.reason !== undefined && app.reason !== ""
                            text: "الحالة: " + app.reason
                            color: "#F6C98D"
                            font.pixelSize: 11
                            wrapMode: Text.WordWrap
                        }
                    }
                }
            }

            Label {
                Layout.fillWidth: true
                Layout.margins: 20
                visible: root.filteredItems().length === 0
                text: root.selectedTab === 2 && !root.inventoryBridgeAvailable
                    ? "لا يمكن قراءة التطبيقات المثبّتة قبل ربط خدمة النظام."
                    : "لا توجد تطبيقات مطابقة للبحث في هذا القسم."
                color: "#A9B8CA"
                horizontalAlignment: Text.AlignHCenter
                wrapMode: Text.WordWrap
            }

            Label {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                Layout.bottomMargin: 18
                text: "الإصدار الحالي للمدير للعرض فقط: لا تثبيت أو تشغيل أو حذف أو تحديث أو منح صلاحيات."
                color: "#8194AA"
                font.pixelSize: 11
                wrapMode: Text.WordWrap
                horizontalAlignment: Text.AlignHCenter
            }
        }
    }
}
