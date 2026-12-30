try:
    from textual.app import App, ComposeResult
    from textual.widgets import Label, Button,Header,OptionList,Footer
    import random
except ImportError:
    print(" !!! Please install Textual /// pip install textual !!! ")

class DICE_Roller(App[None]):
    CSS=""""""

    def compose(self) -> ComposeResult:
        yield Header(show_clock=False, icon="")
        yield OptionList(
            "Coin Flip",
            None,
            "D4",
            "D6",
            "D8",
            "D10",
            "D12",
            "D20",
            "D24",
            "D30",
            None,
            "Custom"

        )
        


if __name__ == "__main__":
    DICE_Roller().run()
