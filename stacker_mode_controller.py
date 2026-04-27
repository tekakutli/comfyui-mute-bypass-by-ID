class StackerModeController:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mode": (["user", "mute", "bypass"], {"default": "user"}),
                "nickname": ("STRING", {"default": "", "multiline": False, "placeholder": "Nickname for Stacker Node"}),
                "connected_stacker_id": ("STRING", {"default": ""}),
            },
            "hidden": {
            },
        }

    RETURN_TYPES = ("STACKER_MODE", "STRING")
    RETURN_NAMES = ("mode_signal", "stacker_info")
    FUNCTION = "get_mode"
    CATEGORY = "mute bypass by ID"

    def get_mode(self, mode, nickname, connected_stacker_id=""):
        # Pass through the selected mode
        # Generate the formatted string: 'SMKC' + connected_stacker_id + nickname
        formatted_string = f"SMKC{connected_stacker_id}{nickname}"
        return (mode, formatted_string)

NODE_CLASS_MAPPINGS = {
    "StackerModeController": StackerModeController
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "StackerModeController": "Stacker Mode Controller"
}
