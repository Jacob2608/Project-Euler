using System;

namespace P1000digitFibonacciNumber
{
    class Program
    {
        static void Main(string[] args)
        {
            //this solution uses a rearangement of Binet's formula for the Fibonacci sequence https://en.wikipedia.org/wiki/Fibonacci_sequence#Computation_by_rounding

            const int digits = 1000; //number of digits we want
            double phi = (1 + Math.Sqrt(5)) / 2; //the golden ratio

            double n = Math.Ceiling((Math.Log10(Math.Sqrt(5)) + digits - 1) / Math.Log10(phi));
            Console.WriteLine(n);
        }
    }
}
