# mashiqlar2_1511
class MenyuElement:
    def __init__(self, nomi, asosiy_narx):
        self.nomi = nomi
        self.asosiy_narx = asosiy_narx

    def tayyorlash_vaqti(self):
        raise NotImplementedError()

    def narx_hisoblash(self, miqdor):
        return self.asosiy_narx * miqdor

    def allergiya_tekshirish(self, ingredient):
      
        return False


class Ovqat(MenyuElement):
    def __init__(self, nomi, asosiy_narx, tayyor_vaqti, ingredientlar):
        super().__init__(nomi, asosiy_narx)
        self.t_vaqt = tayyor_vaqti
        self.ingredientlar = ingredientlar

    def tayyorlash_vaqti(self):
        return self.t_vaqt

    def allergiya_tekshirish(self, ingredient):
        return ingredient.lower() in [i.lower() for i in self.ingredientlar]


class Ichimlik(MenyuElement):
    def __init__(self, nomi, asosiy_narx, t_vaqt=2):
        super().__init__(nomi, asosiy_narx)
        self.t_vaqt = t_vaqt

    def tayyorlash_vaqti(self):
        return self.t_vaqt

class Desert(MenyuElement):
    def __init__(self, nomi, asosiy_narx, t_vaqt=5):
        super().__init__(nomi, asosiy_narx)
        self.t_vaqt = t_vaqt

    def tayyorlash_vaqti(self):
        return self.t_vaqt

  
