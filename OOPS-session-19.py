class Pen:
    def write(self):
        print("Pen is writing with ink.")


class Pencil:
    def write(self):
        print("Pencil is writing with graphite.")


class Marker:
    def write(self):
        print("Marker is writing with color.")


# Creating objects
pen = Pen()
pencil = Pencil()
marker = Marker()

# Storing objects in a list
writing_tools = [pen, pencil, marker]

# Calling write() on every object
for tool in writing_tools:
    tool.write()
