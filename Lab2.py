class Oracle:
    def __init__(self, numbers):
        self.numbers = numbers
    
    def even_odd_check(self):
        score = 0
        for num in self.numbers:
            if num % 2 == 0: # even
                score += 1
            else:
                score -= 1
            
        return score

    def increasing_decreasing_check(self):
        score = 0
        increasing = []
        decreasing = []

        for i in range(len(self.numbers) -1):
            if self.numbers[i] < self.numbers[i + 1]: # increasing
                increasing.append(i)
                score += 1
            elif self.numbers[i] > self.numbers[i + 1]: # decreasing
                decreasing.append(i)
                score += 1
            
        if len(increasing) == 0: # decreasing
            return score
        elif len(decreasing) == 0: # increasing
            return score
        else:
            return 0

    def doubled_halved_number_check(self):
        score = 0
        doubled = []
        halved = []

        for i in range(len(self.numbers) -1): # input: 2 4 8 16 32 
            if self.numbers[i] * 2 == self.numbers[i + 1]: # doubled
                doubled.append(i)
                score += 1
            elif self.numbers[i] // 2 == self.numbers[i + 1]: # halved
                halved.append(i)
                score += 1
            
        if len(doubled) == 0: # halved
            return score * 2
        elif len(halved) == 0: # doubled
            return score * 2
        else:
            return 0
        
    def score_system(self):
        rule = {"Even/Odd" : self.even_odd_check(), 
                "Increasing/Decreasing" : self.increasing_decreasing_check(), 
                "Doubled/Halved" : self.doubled_halved_number_check()}
                
        best_rule_max = max(rule, key=rule.get)
        best_rule_min = min(rule, key=rule.get)
        rule_min = min(rule.values())
        rule_max = max(rule.values())
        print(f"\nScores: {rule}")

        if rule_max > 0 and rule_min >= -1: # handling arbitrary test case
            print(f"\nThe Oracle thinks the sequence follows: {best_rule_max}")
            return best_rule_max
        else:
            print(f"\nThe Oracle thinks the sequence follows: {best_rule_min}")
            return best_rule_min

def main():
    last_rule = None
    program = True

    while program:
        num_list = []
        nums = input("\nEnter a sequence of at least 5 numbers or type 'exit': ")

        if nums == "exit":
            program = False
        else:
            if " " not in nums:
                print("You must separate numbers by space.")
                continue

            nums_split = nums.split()

            if len(nums_split) < 5:
                print("You must provide at least 5 numbers.")
                continue

            try:
                for num in nums_split:
                    num_list.append(int(num))

                oracle = Oracle(num_list)
                current_rule = oracle.score_system() # return best rule

                if last_rule is None:
                    last_rule = current_rule
                else:
                    if last_rule == current_rule:
                        print("\nThis sequence fits the rule")
                    else:
                        print(f"\nThis sequence does not fit the rule {last_rule}. The new rule is {current_rule}.")
                        last_rule = current_rule
                
            except ValueError:
                print("\nAll values must be integers.")
                continue

if __name__ == "__main__":
    main()