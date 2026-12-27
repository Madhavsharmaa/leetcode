class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: x[1], reverse=True)
        curr=0
        op=0
        for box, value in boxTypes:
            
            if curr+box<=truckSize:
                curr+=box
                op+=(box*value)

            else:
                box=truckSize-curr
                op+=(box*value)
                break
            
        return op

        