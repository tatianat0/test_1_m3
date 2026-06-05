import flet as ft
import datetime

def main_page(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.title = 'Мое первое приложение'
    text_hello = ft.Text(value='Hello world')
    greeting_history = []
    history_text = ft.Text(value='История приветствий:')
    favorites = []
    favorites_text = ft.Text(value='Избранные:')

    try:
        with open('history.txt', 'r') as f:
            lines = f.readlines()
            for line in lines:
                greeting_history.append(line.strip())
            history_text.value = "История приветствий:\n" + "\n".join(greeting_history)
    except FileNotFoundError:
        pass

    def on_button_click(_):
        if name_input.value:
            name = name_input.value.strip()
            now = datetime.datetime.now()
            time_str = now.strftime("%Y:%m:%d - %H:%M:%S")
            text_hello.value = f'{time_str} - Привет, {name}!'
            name_input.value = None
            text_hello.color = None
            greeting_history.append(name)
            history_text.value = "История приветствий:\n" + "\n".join(greeting_history)
            with open('history.txt', 'a') as f:
                f.write(name + '\n')
        else:
            text_hello.value = 'Введите имя!'
            text_hello.color = ft.Colors.RED
        page.update()

    def clear_history(_):
        greeting_history.clear()
        history_text.value = "История приветствий:"
        text_hello.value = 'Hello world'
        with open('history.txt', 'w') as f:
            f.write('')
        page.update()

    def add_to_favorites(_):
        if greeting_history:
            name = greeting_history[-1]
            if name not in favorites:
                favorites.append(name)
                favorites_text.value = "Избранные:\n" + "\n".join(favorites)
                page.update()

    name_input = ft.TextField(on_submit=on_button_click)
    button_elevated = ft.Button('send', icon=ft.Icons.SEND, on_click=on_button_click)
    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)
    favorite_button = ft.Button('В избранное', icon=ft.Icons.STAR, on_click=add_to_favorites)

    page.add(text_hello, name_input, button_elevated, history_text, clear_button, favorite_button, favorites_text)

ft.run(main_page)