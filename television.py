class Television:
    """A television class has remote control functionality."""
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """Initialize the television with default settings."""
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__last_volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """Toggle on or off, depending on the mood."""
        self.__status = not self.__status

    def mute(self) -> None:
        """Toggle mute on or off."""
        if self.__status:
            if not self.__muted:
                self.__last_volume = self.__volume
                self.__volume = Television.MIN_VOLUME
                self.__muted = True
            else:
                self.__volume = self.__last_volume
                self.__muted = False

    def channel_up(self) -> None:
        """Move the channel up by 1 if the the tv is on."""
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        """Move the channel down by 1 if the tv is on."""
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    def volume_up(self) -> None:
        """Increase the volume by 1."""
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__last_volume
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """Decrease the volume by 1."""
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__last_volume
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """Return the current power, channel volume."""
        return f'Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}'
