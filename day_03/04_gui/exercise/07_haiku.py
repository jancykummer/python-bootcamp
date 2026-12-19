from guizero import App, Text

message = """Loops within loops again
A silent function returns
The logic is clear"""

app = App(title="Haiku", width=360, height=160)

# TODO: Show the message with a Text widget
message = Text(app, text="Loops within loops again")
next_message = Text(app, text="A silent function returns")
next_message = Text(app, text="The logic is clear")

app.display()
# TODO: Style it with bg, color, font, and italic
message = Text(
    app,
    size=24,
    font="Arial",
    color="white",
    bg="navy",
)
app.display()
