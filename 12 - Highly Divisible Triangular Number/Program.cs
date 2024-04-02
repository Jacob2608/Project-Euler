using System;
using System.Collections.Generic;

namespace PE12___Highly_divisible_triangular_number
{
    class Program
    {
        static int NumOfFactors(int n)
        {
            if (n == 1) return 1;
            if (n == 2) return 2;
            List<Int32> factors = new List<Int32>();
            for (int i = 1; i <= Math.Ceiling(Math.Sqrt(n)); i++)
            {
                if (n % i == 0)
                {
                    if (!factors.Contains(i)) factors.Add(i);
                    if (n / i != i && !factors.Contains(n / i)) factors.Add(n / i); 
                }
            }
            return factors.Count;
        }
        static int TriangleNumber(int n)
        {
            int triangleNumber = 0;
            for (int i = 1; i <= n; i++)
            {
                triangleNumber += i;
            }
            return triangleNumber;
        }
        static void Main(string[] args)
        {
            int i = 1;
            while (true)
            {
                if (NumOfFactors(TriangleNumber(i)) > 500) break;
                i++;
            }

            Console.WriteLine(TriangleNumber(i));
        }
    }
}
