using System;

namespace PE20__Factorial_Digit_Sum
{
    class Program
    {
        static string Reverse(string str)
        {
            string strReverse = "";
            for (int i = str.Length - 1; i >= 0; i--) strReverse += str[i];
            return strReverse;
        }
        static string Multiply(string num, int multiplier) // returns the string of num * multiplier for integer nums and multipliers
        {
            string multiplied = "";

            int spillover = 0;
            for (int i = num.Length - 1; i >= 0; i--)
            {
                int x = Convert.ToInt32(Convert.ToString(num[i])) * multiplier + spillover;
                multiplied += x % 10;
                spillover = (x - x % 10) / 10;
            }
            if (spillover != 0) // this prevents issues when final spilover has more than one digit
            {
                string spilloverS = Convert.ToString(spillover);
                for (int i = spilloverS.Length - 1; i >= 0; i--)
                {
                    multiplied += spilloverS[i];
                }
            }

            return Reverse(multiplied);
        }
        static void Main(string[] args)
        {
            string factorial = "1";
            for (int i = 1; i <= 100; i++) factorial = Multiply(factorial, i);

            int sum = 0;
            for (int i = 0; i < factorial.Length; i++) sum += Convert.ToInt32(Convert.ToString(factorial[i]));
            Console.WriteLine(sum);
        }
    }
}
