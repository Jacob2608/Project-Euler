using System;

namespace PE36__Double_base_Palindromes
{
    class Program
    {
        static string Reverse(string str)
        {
            string reversed = "";
            for (int i = str.Length - 1; i >= 0; i--) reversed += str[i];
            return reversed;
        }
        static string ToBinary(int num)
        {
            //caculating required digits
            int numDigits;
            if (num == 0) numDigits = 1;
            else numDigits = Convert.ToInt32(Math.Floor(Math.Log(num, 2))) + 1;

            //assembling number
            string bin = "";
            int numCheck = 0;

            for(int i = numDigits; i >= 1; i--)
            {
                if (numCheck + Math.Pow(2, i - 1) <= num)
                {
                    bin += "1";
                    numCheck += Convert.ToInt32(Math.Pow(2, i - 1));
                }
                else bin += "0";
            }

            return bin;
        }
        static void Main(string[] args)
        {
            int sum = 0;
            for(int i = 1; i < 1000000; i += 2) //step increase of 2 because if it is a multiple of 2, it will end in a 0 in binary. No numbers here start with a 0 so won't be a palindrome
            {
                if (Reverse(i.ToString()) == i.ToString())
                {
                    string binary = ToBinary(i);
                    if (Reverse(binary) == binary) sum += i;
                }
            }

            Console.WriteLine(sum);
        }
    }
}
