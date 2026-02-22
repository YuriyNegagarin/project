from dataclasses import dataclass

from kivy.lang import Builder
from kivy.properties import ListProperty, StringProperty
from kivy.uix.screenmanager import ScreenManager
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.dialog import MDDialog
from kivymd.uix.screen import MDScreen


KV = '''
#:import dp kivy.metrics.dp

<HeaderLabel@MDLabel>:
    halign: "center"
    theme_text_color: "Primary"
    bold: True

<SubLabel@MDLabel>:
    halign: "center"
    theme_text_color: "Hint"
    font_style: "Caption"

<RegistrationPhoneScreen>:
    name: "phone"
    MDBoxLayout:
        orientation: "vertical"
        padding: dp(20)
        spacing: dp(16)
        md_bg_color: app.bg_color

        MDTopAppBar:
            title: ""
            left_action_items: [["arrow-left", lambda x: None]]
            elevation: 0
            md_bg_color: app.bg_color

        Widget:
            size_hint_y: None
            height: dp(24)

        HeaderLabel:
            text: "С каким номером\nтелефона хотите войти?"
            size_hint_y: None
            height: self.texture_size[1]

        SubLabel:
            text: "На него придет СМС с кодом"
            size_hint_y: None
            height: self.texture_size[1]

        MDTextField:
            id: phone
            mode: "rectangle"
            hint_text: "+7 123 456-78-90"
            helper_text: "Подойдут любые цифры"
            helper_text_mode: "on_focus"
            size_hint_x: 1
            input_filter: "int"

        MDRaisedButton:
            text: "Далее"
            pos_hint: {"center_x": .5}
            md_bg_color: app.btn_color
            on_release: root.go_next(phone.text)

        Widget:

<NameScreen>:
    name: "name"
    MDBoxLayout:
        orientation: "vertical"
        padding: dp(20)
        spacing: dp(16)
        md_bg_color: app.bg_color

        MDTopAppBar:
            title: ""
            left_action_items: [["arrow-left", lambda x: app.root.current = 'phone']]
            elevation: 0
            md_bg_color: app.bg_color

        Widget:
            size_hint_y: None
            height: dp(24)

        HeaderLabel:
            text: "Как вас зовут?"
            size_hint_y: None
            height: self.texture_size[1]

        SubLabel:
            text: "Так вас будут видеть другие пользователи"
            size_hint_y: None
            height: self.texture_size[1]

        MDTextField:
            id: first_name
            mode: "rectangle"
            hint_text: "Имя"

        MDTextField:
            id: last_name
            mode: "rectangle"
            hint_text: "Фамилия (необязательно)"

        MDRaisedButton:
            text: "Ввести имя"
            pos_hint: {"center_x": .5}
            md_bg_color: app.btn_color
            on_release: root.go_next(first_name.text, last_name.text)

        Widget:

<AvatarScreen>:
    name: "avatar"
    MDBoxLayout:
        orientation: "vertical"
        padding: dp(14)
        spacing: dp(8)
        md_bg_color: app.bg_color

        MDTopAppBar:
            title: ""
            left_action_items: [["arrow-left", lambda x: app.root.current = 'name']]
            elevation: 0
            md_bg_color: app.bg_color

        HeaderLabel:
            text: "Каким будет фото профиля?"
        SubLabel:
            text: "Загрузите своё или подберите аватар"

        ScrollView:
            MDGridLayout:
                id: avatar_grid
                cols: 4
                adaptive_height: True
                spacing: dp(10)
                padding: dp(8)

        MDRaisedButton:
            text: "Начать общение"
            pos_hint: {"center_x": .5}
            md_bg_color: [0, 0, 0, 1]
            on_release: app.root.current = "main"

<MainScreen>:
    name: "main"

    MDBoxLayout:
        orientation: "vertical"
        md_bg_color: [0.07, 0.08, 0.12, 1]

        MDTopAppBar:
            id: bar
            title: root.title
            elevation: 0
            md_bg_color: [0.07, 0.08, 0.12, 1]
            right_action_items: [["plus", lambda x: root.add_item()]]

        ScreenManager:
            id: tabs

            MDScreen:
                name: "contacts"
                MDBoxLayout:
                    orientation: "vertical"
                    padding: dp(10)
                    spacing: dp(8)
                    MDTextField:
                        hint_text: "Имя, фамилия или ник"
                        mode: "rectangle"
                    ScrollView:
                        MDList:
                            id: contacts_list

            MDScreen:
                name: "calls"
                MDBoxLayout:
                    orientation: "vertical"
                    padding: dp(10)
                    MDLabel:
                        text: "Пропущенные"
                        theme_text_color: "Hint"
                        size_hint_y: None
                        height: self.texture_size[1]
                    ScrollView:
                        MDList:
                            id: calls_list

            MDScreen:
                name: "chats"
                MDBoxLayout:
                    orientation: "vertical"
                    padding: dp(10)
                    spacing: dp(8)
                    MDTextField:
                        hint_text: "Люди, чаты и сообщения"
                        mode: "rectangle"
                    ScrollView:
                        MDList:
                            id: chats_list

            MDScreen:
                name: "settings"
                ScrollView:
                    MDList:
                        id: settings_list

        MDBottomNavigation:
            panel_color: [0.1, 0.1, 0.13, 1]
            text_color_active: [0.0, 0.5, 1, 1]

            MDBottomNavigationItem:
                name: "contacts_tab"
                text: "Контакты"
                icon: "account-group"
                on_tab_release: root.switch_tab("contacts", "Контакты")

            MDBottomNavigationItem:
                name: "calls_tab"
                text: "Звонки"
                icon: "phone"
                on_tab_release: root.switch_tab("calls", "Звонки")

            MDBottomNavigationItem:
                name: "chats_tab"
                text: "Чаты"
                icon: "message"
                on_tab_release: root.switch_tab("chats", "Чаты")

            MDBottomNavigationItem:
                name: "settings_tab"
                text: "Настройки"
                icon: "cog"
                on_tab_release: root.switch_tab("settings", "Настройки")
'''


@dataclass
class Profile:
    phone: str = ""
    first_name: str = ""
    last_name: str = ""
    avatar: str = ""


class RegistrationPhoneScreen(MDScreen):
    def go_next(self, phone: str):
        digits = "".join(ch for ch in phone if ch.isdigit())
        if not digits:
            MDApp.get_running_app().show_info("Введите хотя бы одну цифру")
            return
        app = MDApp.get_running_app()
        app.profile.phone = digits
        app.root.current = "name"


class NameScreen(MDScreen):
    def go_next(self, first_name: str, last_name: str):
        if not first_name.strip():
            MDApp.get_running_app().show_info("Введите имя")
            return
        app = MDApp.get_running_app()
        app.profile.first_name = first_name.strip()
        app.profile.last_name = last_name.strip()
        app.root.current = "avatar"


class AvatarScreen(MDScreen):
    avatars = ListProperty([
        "🐱", "🦊", "🐼", "🐯", "🐸", "🦉", "🐺", "🐵", "🐶", "🦄", "🐲", "🐹"
    ])

    def on_pre_enter(self, *args):
        grid = self.ids.avatar_grid
        grid.clear_widgets()
        for emoji in self.avatars:
            from kivymd.uix.button import MDRectangleFlatButton

            btn = MDRectangleFlatButton(
                text=emoji,
                font_size="28sp",
                on_release=lambda x, e=emoji: self.select_avatar(e),
            )
            grid.add_widget(btn)

    def select_avatar(self, emoji: str):
        MDApp.get_running_app().profile.avatar = emoji


class MainScreen(MDScreen):
    title = StringProperty("Контакты")

    def on_pre_enter(self, *args):
        self.populate_data()

    def populate_data(self):
        from kivymd.uix.list import OneLineAvatarIconListItem, OneLineListItem
        from kivymd.uix.label import MDLabel

        contacts = self.ids.contacts_list
        calls = self.ids.calls_list
        chats = self.ids.chats_list
        settings = self.ids.settings_list

        for widget in (contacts, calls, chats, settings):
            widget.clear_widgets()

        for name in ["Маша", "Михаил", "Полина", "Артём", "Ника"]:
            contacts.add_widget(OneLineListItem(text=name))

        calls.add_widget(OneLineListItem(text="Михаил — Пропущенный"))

        for chat in ["Тест", "Теперь в Макс 👉 Напиши что-нибудь!", "Михаил"]:
            chats.add_widget(OneLineAvatarIconListItem(text=chat))

        for item in [
            "Уведомления", "Приватность", "Сообщения", "Папки",
            "Экономия батареи и сети", "Память", "Оформление", "Помощь", "О приложении",
        ]:
            settings.add_widget(OneLineListItem(text=item))

        profile = MDApp.get_running_app().profile
        settings.add_widget(MDLabel(text=f"Профиль: {profile.first_name} {profile.last_name}".strip(), halign="center"))

    def switch_tab(self, tab_name: str, title: str):
        self.ids.tabs.current = tab_name
        self.title = title

    def add_item(self):
        app = MDApp.get_running_app()
        if self.ids.tabs.current == "chats":
            app.open_chat_dialog()
        else:
            app.show_info("Добавление доступно на вкладке Чаты")


class RootManager(ScreenManager):
    pass


class NemaxApp(MDApp):
    bg_color = [0.95, 0.95, 0.95, 1]
    btn_color = [0.55, 0.56, 0.60, 1]

    def build(self):
        self.title = "НЕМАКС"
        self.theme_cls.theme_style = "Dark"
        self.profile = Profile()
        Builder.load_string(KV)

        manager = RootManager()
        manager.add_widget(RegistrationPhoneScreen())
        manager.add_widget(NameScreen())
        manager.add_widget(AvatarScreen())
        manager.add_widget(MainScreen())
        return manager

    def show_info(self, text: str):
        dialog = MDDialog(text=text)
        dialog.open()

    def open_chat_dialog(self):
        from kivymd.uix.textfield import MDTextField
        from kivymd.uix.button import MDRaisedButton

        field = MDTextField(hint_text="Название искусственного чата")

        def save_chat(*_):
            title = field.text.strip()
            if title:
                main = self.root.get_screen("main")
                from kivymd.uix.list import OneLineAvatarIconListItem

                main.ids.chats_list.add_widget(OneLineAvatarIconListItem(text=title))
                self.show_info("Чат создан")
            dialog.dismiss()

        dialog = MDDialog(
            title="Создать искусственный чат",
            type="custom",
            content_cls=MDBoxLayout(field, adaptive_height=True),
            buttons=[MDRaisedButton(text="Сохранить", on_release=save_chat)],
        )
        dialog.open()


if __name__ == "__main__":
    NemaxApp().run()
