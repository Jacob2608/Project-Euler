using System;

namespace PE4__Largest_Palindrome_Product
{
    class Program
    {
        static bool IsPalindrome(string number)
        {
            string reverse = "";
            for (int i = 0; i < number.Length; i++)
            {
                reverse += number[number.Length - i - 1];
            }
            if (number == reverse) return true;
            return false;
        }
        static void Main(string[] args)
        {
            int largest = 0;
            for (int i = 100; i < 1000; i++)
            {
                for (int j = 100; j < 1000; j++)
                {
                    if (i != j && IsPalindrome(Convert.ToString(i * j)) && i * j > largest) largest = i * j;
                }
            }
            Console.WriteLine(Convert.ToString(largest)); //largest palindrome product of 2 3-digit numbers
        }
    }
}
