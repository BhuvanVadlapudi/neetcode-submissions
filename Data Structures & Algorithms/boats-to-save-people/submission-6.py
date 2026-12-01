class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        n = len(people)
        people.sort()

        l = 0
        r = n - 1

        tb = 0

        while(l <= r):
            if(people[l] == limit):
                tb += 1
                people[l] = limit + 10
                l += 1
            elif(people[r] == limit):
                tb += 1
                people[r] = limit + 10
                r -= 1
            else:
                tw = people[l] + people[r]
                if(tw <= limit):
                    tb += 1
                    people[l] = limit + 10
                    people[r] = limit + 10
                    l += 1
                    r -= 1
                else:
                    if(people[r] < limit):
                        tb += 1
                        people[r] = limit + 10
                        r -= 1
                    elif(people[l] < limit):
                        tb += 1
                        people[l] = limit + 10
                        l += 1
                    else:
                        r -= 1
        
        return tb


