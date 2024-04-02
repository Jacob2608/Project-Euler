using System;

namespace PE17__Number_letter_counts
{
    class Program
    {
        static string IntAsString1(int num) //a function to convert a number to its character form, able to hand integers 1 - 99
        {
            string[] numWords = { "", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen" };

            string numString = "";
            if (num <= 15)
            {
                numString = numWords[num];
            }
            else if (num <= 19)
            {
                numString = numWords[num - 10];
                if (numString[numString.Length - 1] != 't') numString += "t";
                numString += "een";
            }
            else if (num <= 29)
            {
                numString = "twenty " + numWords[num % 10];
            }
            else if (num <= 39)
            {
                numString = "thirty " + numWords[num % 10];
            }
            else if (num <= 49)
            {
                numString = "forty " + numWords[num % 10];
            }
            else if (num <= 59)
            {
                numString = "fifty " + numWords[num % 10];
            }
            else if (num <= 99)
            {
                numString = numWords[(num - num % 10) / 10];
                if (numString[numString.Length - 1] != 't') numString += "t";
                numString += "y " + numWords[num % 10];
            }

            return numString;
        }
        static string IntAsString2(int num) //a function to convert a number to its character form, able to hand integers 100 - 999
        {
            string[] numWords = { "", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen" };

            string numString = "";

            numString += numWords[(num - num % 100) / 100] + " hundred ";
            if (num % 100 != 0) numString += "and ";
            numString += IntAsString1(num % 100);

            return numString;
        }
        static void Main(string[] args)
        {
            int characterCount = 0; 
            for (int i = 1; i <= 1000; i++)
            {
                string number = "";

                if (i <= 99) number = IntAsString1(i);
                else if (i <= 999) number = IntAsString2(i);
                else if (i == 1000) number = "one thousand";

                Console.WriteLine(number);

                for (int j = 0; j < number.Length; j++)
                {
                    if (number[j] != ' ') characterCount++;
                }
            }

            Console.WriteLine(characterCount);
        }
    }
}
