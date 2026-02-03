class TrafficLight:
    def __init__(self):
        self.state = "RED"

    def change(self):
        if self.state == "RED":
            self.state = "GREEN"
        elif self.state == "GREEN":
            self.state = "YELLOW"
        elif self.state == "YELLOW":
            self.state = "RED"

    def action(self):
        if self.state == "RED":
            print("STOP")
        elif self.state == "YELLOW":
            print("GET READY")
        elif self.state == "GREEN":
            print("GO")


if __name__ == "__main__":
    traffic_light = TrafficLight()

    for _ in range(6):
        traffic_light.action()
        traffic_light.change()

