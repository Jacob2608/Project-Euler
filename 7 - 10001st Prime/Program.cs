using System;

namespace PE7__10001st_prime
{
    class Program
    {
        static bool Prime(double n)
        {
            for (int i = 2; i <= Math.Ceiling(Math.Sqrt(n + 1)) - 1; i++) //Sqrt for efficiency, Ceiling so it's always an integer, - 1 so it doesn't do x/x on small numbers and I can't explain num + 1 but it doesn't work for 4, 9 and 25 without it
            {
                if (n % i == 0) return false;
            }
            return true;
        }
        static void Main(string[] args)
        {
            int number = 2;
            int prime = 0;

            while (prime < 10001)
            {
                if (Prime(number) == true)
                {
                    prime++;
                    Console.WriteLine(prime + ". " + number);
                }
                number++;
            }
        }
    }
}
