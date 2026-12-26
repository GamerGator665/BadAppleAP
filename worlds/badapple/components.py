from worlds.LauncherComponents import Component, Type, components, launch


def run_client(*args: str):
    from .client import run_as_textclient as badTheApple

    launch(badTheApple, name = "Bad Apple Client", args=args)


components.append(
    Component(
        "Bad Apple Client",
        func = run_client,
        game_name = "Bad Apple",
        component_type = Type.CLIENT,
    )
)