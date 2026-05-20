class Solution:
    def ProcessSample(self, dict):
        curr = ""
        arr = []
        for key in dict:
            if dict[key] == '-' and len(curr) > 0:
                arr.append(curr)
                curr = ""
            elif dict[key] != '-':
                curr += dict[key]
        if len(curr) > 0:
            arr.append(curr)
        # return the the longest string
        
        curr = arr[0]
        for i in range(len(arr)):
            if len(arr[i]) > len(curr):
                curr = arr[i]
        def OnMessageComplete(str):
            print(str)

        OnMessageComplete(curr)


                

    
