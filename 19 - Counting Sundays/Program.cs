using System;

namespace PE19__Counting_Sundays
{
    class Program
    {
        static bool Leap(int year)
        {
            if ((year % 400 == 0) || (year % 100 != 0 && year % 4 == 0)) // if it is a century divisble by 400 or a non-century divisible by four
            {
                return true;
            }
            return false;
        }
        static void Main(string[] args)
        {
            string[] daysOfWeek = { "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun" };
            int[] daysInMonth = { 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31 }; // does not take into account Feb having 29 days on a leap year

            // start at Mon 01/01/1900
            int numDay = 1; // 01/01/1900 is the first day, 02/01/1900 is the second...
            int day = 1;
            int month = 1;
            int year = 1900;

            int sundaysOnFirst = 0;
            while (true)
            {
                // output and increment test value
                Console.WriteLine(daysOfWeek[(numDay - 1) % 7] + " {0}/{1}/{2}", day, month, year);

                if (day == 1 && daysOfWeek[(numDay - 1) % 7] == "Sun" && year >= 1901) sundaysOnFirst++;

                // end condition
                if (day == 31 && month == 12 && year == 2000) break; // end on 31/12/2000

                // increment date
                numDay++;

                if (day == 31 && month == 12) year++;

                int x = daysInMonth[month - 1]; // temporary variable for the number of days in the month
                if (month == 2 && Leap(year)) x = 29;

                if (day == x) month = month % 12 + 1;
                day = day % x + 1;
            }
            Console.WriteLine(sundaysOnFirst);
        }
    }
}
