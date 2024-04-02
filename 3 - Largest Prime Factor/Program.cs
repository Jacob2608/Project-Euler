using System;

namespace PE3__Largest_prime_factor
{
    class Program
    {
        static bool Prime(long n)
        {
            if (n == 1) return false;
            if (n == 2) return true;
            for (int i = 2; i <= Math.Ceiling(Math.Sqrt(n)); i++)
            {
                if (n % i == 0) return false;
            }
            return true;
        }
        static void Main(string[] args)
        {
            Console.WriteLine("Number:");
            long num = Convert.ToInt64(Console.ReadLine()); //gets number
            Console.WriteLine("\nPrime Factors:");

            for(int i = 2; !Prime(num); i++)
            {
                if(num % i == 0 && Prime(i) == true)
                {
                    num = num / i;
                    Console.WriteLine(i);
                    i = 1;
                }
            }
            Console.WriteLine(num);
        }
    }
}
