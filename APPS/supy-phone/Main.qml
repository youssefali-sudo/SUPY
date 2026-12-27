import QtQuick 2.12
import QtQuick.Controls 2.12
import QtQuick.Layouts 1.12

ApplicationWindow {
    id: window
    visible: true
    width: 420
    height: 780
    minimumWidth: 320
    minimumHeight: 520
    title: "SUPY Phone"
    color: "#0b1220"

    property string statusText: "اختر اتصالاً أو رسالة؛ الإرسال النهائي يتم من تطبيق النظام."
    property color accent: "#65c7f2"

    function normalizedNumber() {
        var value = phoneNumber.text.trim().replace(/[\\s().-]/g, "")
        if (value.length < 3 || !/^\\+?[0-9]+$/.test(value))
            return ""
        return value
    }

    function openDialer() {
        var number = normalizedNumber()
        if (!number.length) {
            statusText = "أدخل رقم هاتف صحيحاً أولاً."
            return
        }
        var opened = Qt.openUrlExternally("tel:" + number)
        statusText = opened
            ? "تم تمرير الطلب إلى تطبيق الاتصال؛ راجع الرقم قبل بدء المكالمة."
            : "تطبيق الاتصال غير متاح على هذه المنصة حالياً."
    }

    function openMessages() {
        var number = normalizedNumber()
        if (!number.length) {
            statusText = "أدخل رقم هاتف صحيحاً أولاً."
            return
        }
        var body = messageBody.text.trim()
        if (!body.length) {
            statusText = "اكتب نص الرسالة أولاً."
            return
        }
        var uri = "sms:" + number + "?body=" + encodeURIComponent(body)
        var opened = Qt.openUrlExternally(uri)
        statusText = opened
            ? "تم فتح تطبيق الرسائل بالنص؛ راجع المستلم واضغط إرسال داخله."
            : "تطبيق الرسائل غير متاح على هذه المنصة حالياً."
    }

    header: ToolBar {
        background: Rectangle { color: "#111d31" }
        RowLayout {
            anchors.fill: parent
            Label {
                text: "SUPY Phone"
                color: "white"
                font.pixelSize: 21
                font.bold: true
                Layout.fillWidth: true
                Layout.leftMargin: 16
            }
            Label {
                text: "اتصال ورسائل"
                color: "#8ed8fa"
                Layout.rightMargin: 16
            }
        }
    }

    ScrollView {
        anchors.fill: parent
        clip: true
        ColumnLayout {
            width: parent.width
            spacing: 16

            Rectangle {
                Layout.fillWidth: true
                Layout.margins: 16
                radius: 20
                color: "#14243a"
                border.color: "#294866"
                implicitHeight: 145
                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 18
                    spacing: 8
                    Label {
                        text: "اتصالاتك في مكان واحد"
                        color: "white"
                        font.pixelSize: 22
                        font.bold: true
                    }
                    Label {
                        text: "واجهة SUPY للمكالمات والرسائل الخلوية"
                        color: "#b8c9da"
                        wrapMode: Text.WordWrap
                    }
                    Label {
                        text: "تعمل عبر تطبيقات وخدمات الاتصالات الموثوقة في النظام."
                        color: "#83cbed"
                        wrapMode: Text.WordWrap
                        font.pixelSize: 12
                    }
                }
            }

            Label {
                text: "رقم الهاتف"
                color: "#e6eef7"
                font.bold: true
                Layout.leftMargin: 18
            }
            TextField {
                id: phoneNumber
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                placeholderText: "+20..."
                inputMethodHints: Qt.ImhDialableCharactersOnly
                color: "white"
                placeholderTextColor: "#91a4ba"
                background: Rectangle {
                    radius: 12
                    color: "#14243a"
                    border.color: "#35516f"
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                radius: 16
                color: "#14243a"
                border.color: "#294866"
                implicitHeight: 112
                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 14
                    Label {
                        text: "مكالمة صوتية"
                        color: "white"
                        font.bold: true
                        font.pixelSize: 17
                    }
                    Button {
                        Layout.fillWidth: true
                        text: "فتح تطبيق الاتصال"
                        onClicked: openDialer()
                        contentItem: Label {
                            text: parent.text
                            color: "#071522"
                            font.bold: true
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }
                        background: Rectangle {
                            radius: 10
                            color: "#65c7f2"
                        }
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                radius: 16
                color: "#14243a"
                border.color: "#294866"
                implicitHeight: 230
                ColumnLayout {
                    anchors.fill: parent
                    anchors.margins: 14
                    spacing: 10
                    Label {
                        text: "رسالة SMS"
                        color: "white"
                        font.bold: true
                        font.pixelSize: 17
                    }
                    TextArea {
                        id: messageBody
                        Layout.fillWidth: true
                        Layout.preferredHeight: 105
                        placeholderText: "اكتب رسالة نصية..."
                        color: "white"
                        wrapMode: TextEdit.Wrap
                        background: Rectangle {
                            radius: 10
                            color: "#0b1728"
                            border.color: "#35516f"
                        }
                    }
                    Button {
                        Layout.fillWidth: true
                        text: "فتح تطبيق الرسائل"
                        onClicked: openMessages()
                        contentItem: Label {
                            text: parent.text
                            color: "white"
                            font.bold: true
                            horizontalAlignment: Text.AlignHCenter
                            verticalAlignment: Text.AlignVCenter
                        }
                        background: Rectangle {
                            radius: 10
                            color: "#245b83"
                        }
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.leftMargin: 16
                Layout.rightMargin: 16
                Layout.bottomMargin: 20
                radius: 12
                color: "#102b3a"
                border.color: "#24516a"
                implicitHeight: notice.implicitHeight + 24
                Label {
                    id: notice
                    anchors.fill: parent
                    anchors.margins: 12
                    text: window.statusText
                    color: "#a9d9f0"
                    wrapMode: Text.WordWrap
                    horizontalAlignment: Text.AlignRight
                }
            }
        }
    }
}
