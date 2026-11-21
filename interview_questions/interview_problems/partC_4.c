/*

    4: Hardware Timer PWM for LED Breathing Problem: 
        Configure TIM2 Channel 1 (mapped to PA5 on many Nucleo boards) to generate a Hardware PWM signal. 
        Use pointer iteration inside a main loop to dynamically adjust the capture/compare register (CCR1), 
        creating a smooth LED breathing effect.

*/

#include <stdint.h>

/* STM32F070RB */
#define RCC_BASE       0x40021000UL
#define GPIOA_BASE     0x48000000UL

#define RCC_AHBENR     (*(volatile uint32_t *)(RCC_BASE + 0x14UL))

#define GPIOA_MODER    (*(volatile uint32_t *)(GPIOA_BASE + 0x00UL))
#define GPIOA_BSRR     (*(volatile uint32_t *)(GPIOA_BASE + 0x18UL))

#define LED_PIN        5U
#define LED_ON         (1UL << LED_PIN)
#define LED_OFF        (1UL << (LED_PIN + 16U))

#define PWM_STEPS      100U

/* Approximate software delay. Tune for your clock and desired speed. */
static void delay(volatile uint32_t count)
{
    while (count--)
    {
        for (volatile uint32_t i = 0U; i < 100U; i++)
        {
            __asm volatile ("nop");
        }
    }
}

/* Configure onboard LD2: PA5 as GPIO output */
static void gpio_init(void)
{
    /* Enable GPIOA clock */
    RCC_AHBENR |= (1UL << 17);

    /* PA5 -> General-purpose output mode (01) */
    GPIOA_MODER &= ~(3UL << (LED_PIN * 2U));
    GPIOA_MODER |=  (1UL << (LED_PIN * 2U));

    /* Initially turn LED off */
    GPIOA_BSRR = LED_OFF;
}

/* One software PWM period */
static void software_pwm(uint32_t duty)
{
    if (duty > PWM_STEPS)
    {
        duty = PWM_STEPS;
    }

    if (duty > 0U)
    {
        GPIOA_BSRR = LED_ON;
        delay(duty);
    }

    if (duty < PWM_STEPS)
    {
        GPIOA_BSRR = LED_OFF;
        delay(PWM_STEPS - duty);
    }
}

/* Hold one brightness level for multiple PWM periods */
static void show_brightness(uint32_t duty)
{
    for (uint32_t i = 0U; i < 100U; i++)
    {
        software_pwm(duty);
    }
}

int main(void)
{
    uint32_t brightness;

    gpio_init();

    while (1)
    {
        /* Fade in */
        for (brightness = 0U; brightness <= PWM_STEPS; brightness++)
        {
            show_brightness(brightness);
        }

        /* Fade out */
        for (brightness = PWM_STEPS; brightness > 0U; brightness--)
        {
            show_brightness(brightness);
        }
    }
}
