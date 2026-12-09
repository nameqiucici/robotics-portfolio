from os import name


class Robot:
    def __init__(self, name, battery=100):
        self.name = name
        self.battery = battery

    def move(self, steps):
        # TODO：每走一步电量-1；电量不够就提示"电量不足"，别扣成负数
        if self.battery - steps != 0:
            self.battery = self.battery- steps
            print(f"{self.name},走了{steps}步，目前电量{self.battery}")
        else:
            print(f"f{self.name}电量不足。目前剩余电量为{self.battery}")



    def charge(self):
        # TODO：电量回满 100，打印"XX 充电完成，电量 100%"
        self.battery = 100
        print(f'{self.name} 充电完成，电量 100%')
class DogRobot(Robot):
    def move(self, steps):
        print("四条腿一起走")
        super().move(steps)



''''
r = Robot("小鲸", 50)
r.move(10)
print(r.battery)   # 应该 40
r.charge()
print(r.battery)'''   # 应该 100
d = DogRobot("旺财", 20)
d.move(5)
d.charge()
