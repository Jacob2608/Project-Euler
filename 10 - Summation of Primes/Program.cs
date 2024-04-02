using System;

namespace PE10__Summation_of_primes
{
    class Program
    {
        static bool IsPrime(int n)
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
            long sum = 0;
            int num = 1;

            while (num < 2000000)
            {
                if (IsPrime(num)) sum += num;
                num++;
            }

            Console.WriteLine(sum);
        }
    }
}
