using System;

namespace EvenFibonacciNumbers
{
    class Program
    {
        static bool Even(int num)
        {
            if (num % 2 == 0)
            {
                return true;
            }
            return false;
        }
        static void Main(string[] args)
        {
            int sequenceCurrent = 1;
            int sequenceNext = 2;
            int plac = sequenceNext; //placeholder
            int sum = 0;

            while (sequenceNext < 4000000)
            {
                if (Even(sequenceCurrent) == true)
                {
                    sum += sequenceCurrent;
                }
                sequenceNext = sequenceCurrent + sequenceNext;
                sequenceCurrent = plac;
                plac = sequenceNext;
            }
            if (Even(sequenceCurrent) == true)
            {
                sum += sequenceCurrent;
            }
            Console.WriteLine(sum);
        }
    }
}
