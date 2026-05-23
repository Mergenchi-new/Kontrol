class NotificationMixin:
    def send_notification(self, message):
        print(f"[БИЛДИРҮҮ -> {self.name}]: {message}")

class LoggerMixin:
    def log_status(self):
        print(f"[СИСТЕМАЛЫК ЛОГ]: {self.name} учурда системада активдүү.")