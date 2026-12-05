from threading import Thread


class BackgroundRunner:
    """
    Execute work in a background thread.
    """

    def run(
        self,
        target,
        args=(),
    ) -> None:
        """
        Execute a function in a background thread.
        """

        thread = Thread(
            target=target,
            args=args,
            daemon=True,
        )

        thread.start()