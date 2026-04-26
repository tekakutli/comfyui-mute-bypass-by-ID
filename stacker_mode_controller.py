class StackerModeController:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "mode": (["user", "mute", "bypass"], {"default": "user"}),
            }
        }

    RETURN_TYPES = ("STACKER_MODE",)
    RETURN_NAMES = ("mode_signal",)
    FUNCTION = "get_mode"
    CATEGORY = "mute bypass by ID"

    def get_mode(self, mode):
        # Pass through the selected mode
        return (mode,)

NODE_CLASS_MAPPINGS = {
    "StackerModeController": StackerModeController
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "StackerModeController": "Stacker Mode Controller"
}
