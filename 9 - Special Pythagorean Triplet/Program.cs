using System;

namespace PE9__Special_Pythagorean_triplet
{
    class Program
    {
        static void Main(string[] args)
        {
            double c;
            for (int a = 1; a < 1000; a++)
            {
                for (int b = a + 1; b < 1000; b++)
                {
                    c = Math.Sqrt(a * a + b * b);
                    if (c % 1 == 0 && a + b + c == 1000)
                    {
                        Console.WriteLine("a= " + Convert.ToString(a) + " | b= " + Convert.ToString(b) + " | c= " + Convert.ToString(c) + " | Sum: " + Convert.ToString(a + b + c) + " | Product: " + Convert.ToString(a * b * c));
                    }
                }
            }
        }
    }
}
