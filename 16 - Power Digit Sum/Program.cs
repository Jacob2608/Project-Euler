using System;

namespace PE16__Power_Digit_Sum
{
    class Program
    {
        static string Reverse(string str)
        {
            string strReverse = "";
            for (int i = str.Length - 1; i >= 0; i--) strReverse += str[i];
            return strReverse;
        }
        static string StringDouble (string n)
        {
            string nDoubled = "";

            int spillover = 0;
            for (int i = n.Length - 1; i >= 0; i--)
            {
                int x = Convert.ToInt32(Convert.ToString(n[i])) * 2 + spillover;
                nDoubled += x % 10;
                spillover = (x - x % 10) / 10;
            }
            if (spillover != 0) nDoubled += spillover;

            return Reverse(nDoubled);
        }
        static void Main(string[] args)
        {
            string power = "1";
            for (int i = 0; i < 1000; i++) power = StringDouble(power);

            int digitSum = 0;
            for (int i = 0; i < power.Length; i++) digitSum += Convert.ToInt32(Convert.ToString(power[i]));

            Console.WriteLine(digitSum);
        }
    }
}
