class Solution:
    def maxProfit(self, prices: list[int]) -> int:
      nafa = 0
      vikat = prices[0]
      for i in range(1,len(prices)):
          attacha_nafa=prices[i]-vikat
          if attacha_nafa>nafa:
             nafa = attacha_nafa
          if prices[i]<vikat:
             vikat = prices[i]
      return nafa
        