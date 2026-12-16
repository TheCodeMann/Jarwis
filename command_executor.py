from pycaw.pycaw import AudioUtilities
import screen_brightness_control as sbc


class CommandExecutor:

    def __init__(self):
        self.speakers = AudioUtilities.GetSpeakers()
        self.volume = self.speakers.EndpointVolume

    def increase_volume(self, percentage: int):
        current_volume = self.volume.GetMasterVolumeLevelScalar()

        new_volume = current_volume + percentage / 100

        new_volume = min(1.0, new_volume)

        self.volume.SetMasterVolumeLevelScalar(new_volume, None)

        return round(new_volume * 100)

    def decrease_volume(self, percentage: int):
        current_volume = self.volume.GetMasterVolumeLevelScalar()

        new_volume = current_volume - percentage / 100

        new_volume = max(0.0, new_volume)

        self.volume.SetMasterVolumeLevelScalar(new_volume, None)

        return round(new_volume * 100)

    def increase_brightness(self, percentage: int):
        current_brightness = sbc.get_brightness(display=0)[0]

        new_brightness = current_brightness + percentage

        new_brightness = min(100, new_brightness)

        sbc.set_brightness(new_brightness, display=0)

        return new_brightness

    def decrease_brightness(self, percentage: int):
        current_brightness = sbc.get_brightness(display=0)[0]

        new_brightness = current_brightness - percentage

        new_brightness = max(0, new_brightness)

        sbc.set_brightness(new_brightness, display=0)

        return new_brightness