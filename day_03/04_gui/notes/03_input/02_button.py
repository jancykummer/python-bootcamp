from guizero import App, PushButton


def say_hello():

    Text(app,"Button pressed")


app = App(title="Greeter", width=300, height=150)
PushButton(app, text="Press me", command=say_hello)

app.display()
