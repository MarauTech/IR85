// Adaptation of TV-B-Gone 1.2 by Mitch Altman and Limor Fried (2009).
// https://github.com/adafruit/TV-B-Gone-kit  CC BY-SA 2.5
// EU, active-high driver, 8 MHz crystal or internal RC, start/stop button, status LED.
#include <avr/io.h>
#include <avr/pgmspace.h>
#include <avr/power.h>
#include <util/delay.h>
#include "main.h"
extern const struct IrCode * const EUpowerCodes[] PROGMEM;
extern const uint8_t num_EUcodes;
#define STATUS _BV(PB2)
#define KEY _BV(PB1)
#define IR _BV(PB0)
static void wait10(uint16_t n){
 while(n>=3000){_delay_loop_2(60000);n-=3000;}
 if(n)_delay_loop_2(n*20);
}
static void sendcode(uint8_t idx){
 const struct IrCode *c=pgm_read_ptr(EUpowerCodes+idx);
 uint8_t freq=pgm_read_byte(&c->timer_val), n=pgm_read_byte(&c->numpairs);
 uint8_t bits=pgm_read_byte(&c->bitcompression), b=0,left=0;
 const uint16_t *times=pgm_read_ptr(&c->times);
 const uint8_t *p=c->codes;
 OCR0A=freq;
 while(n--){
  uint8_t j=0;
  for(uint8_t k=0;k<bits;k++){
   if(!left){b=pgm_read_byte(p++);left=8;}
   j=(j<<1)|((b>>--left)&1);
  }
  uint16_t on=pgm_read_word(times+2*j),off=pgm_read_word(times+2*j+1);
  if(freq){TCNT0=0;TCCR0A=_BV(COM0A0)|_BV(WGM01);TCCR0B=_BV(CS00);}
  else PORTB|=IR;
  wait10(on);
  TCCR0B=0;TCCR0A=0;PORTB&=~IR;
  wait10(off);
 }
}
static void release(void){do{while(!(PINB&KEY)){} _delay_ms(25);}while(!(PINB&KEY));}
int main(void){
 clock_prescale_set(clock_div_1);
 PORTB=KEY;DDRB=STATUS|IR;
 for(uint8_t i=0;i<2;i++){PORTB|=STATUS;_delay_ms(100);PORTB&=~STATUS;_delay_ms(140);}
 for(;;){
  release();
  do{while(PINB&KEY){} _delay_ms(20);}while(PINB&KEY);
  release();
  for(uint8_t i=0;i<num_EUcodes;i++){
   PORTB|=STATUS;sendcode(i);PORTB&=~STATUS;
   for(uint8_t k=0;k<50;k++){if(!(PINB&KEY))goto done;_delay_ms(5);}
  }
  done: PORTB&=~(STATUS|IR);
 }
}

