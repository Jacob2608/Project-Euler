using System;

namespace PE5__Smallest_multiple
{
    class Program
    {
        static bool Divisible(int num)
        {
            //divisible by numbers 1-20
            for (int i = 1; i <= 20; i++)
            {
                if (num % i != 0) //num not divisible by i
                {
                    return false;
                }
            }
            return true;
        }
        static void Main(string[] args)
        {
            int number = 1;
            while (Divisible(number) == false)
            {
                number++;
            }
            Console.WriteLine(Convert.ToString(number));
        }
    }
}
