class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        
        i=1
        while i<=iterations:
            d=2*init
            init=init-(learning_rate*d)
            i=i+1
        return round(init,5)
