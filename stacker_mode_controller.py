class StackerModeController:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mode": (["user", "mute", "bypass"], {"default": "user"}),
                "nickname": ("STRING", {"default": "", "multiline": False, "placeholder": "Nickname for Stacker Node"}),
                "connected_stacker_id": ("STRING", {"default": ""}),
            },
        }

    RETURN_TYPES = ("STACKER_MODE",)
    RETURN_NAMES = ("mode_signal",)
    FUNCTION = "get_mode"
    CATEGORY = "mute bypass by ID"

    def get_mode(self, mode, nickname, connected_stacker_id=""):
        # Store for JavaScript
        self._connected_stacker_id = connected_stacker_id
        self._nickname = nickname
        return (mode,)  # Only return mode

NODE_CLASS_MAPPINGS = {
    "StackerModeController": StackerModeController
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "StackerModeController": "Stacker Mode Controller"
}
