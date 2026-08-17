class VertexCoverChromosome:
    """
    Based on code from https://www.pythonlikeyoumeanit.com/Module4_OOP/Special_Methods.html.

    """
    def __init__(self,*args):
        if len(args) == 1 and hasattr(args[0], '__iter__'):
            self._data = list(args[0])
        elif len(args) == 0:
            self._data = []
        else:
            self._data = list(args)

    def __getitem__(self, index):
        item = self._data[index]
        if isinstance(index,slice): #for splits
            return VertexCoverChromosome(item)
        else:
            return item

    def __setitem__(self, key, value):
        self._data[key] = value

    def __len__(self):
        return len(self._data)

    def __repr__(self):
        return '[' + ''.join(self._data) +']'

    def __contains__(self, item):
        return item in self._data

    def append(self, item):
        self._data.append(item)

    def extend(self, itemList):
        self._data.extend(itemList)

    def getDataList(self):
        return self._data

    def __add__(self, chromosome):
        result = VertexCoverChromosome()
        result.extend(self._data)
        result.extend(chromosome.getDataList())
        return result

    def insert(self, index, item):
        self._data.insert(index, item)

    def pop(self, index):
        value = self._data.pop(index)
        return value

    def copy(self):
        return VertexCoverChromosome(self._data)
