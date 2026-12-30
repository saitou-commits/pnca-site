/* PNCA public guide. Keep the choice of branch, search terms and counts on this device. */
(() => {
 'use strict';
 const params = new URLSearchParams(location.search);
 const approved = new Map([['x_organic_social',3],['instagram_organic_social',4],['tiktok_organic_social',5],['x_paid_social',15],['instagram_paid_social',16]]);
 const campaign = params.get('utm_source')+'_'+params.get('utm_medium');
 const routes = {"3":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=TCqj7n&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC00lEQVR42u3bQW7rMAxF0ex/0+20KGy+S1li0uJmUhQ/tnUKyKIe9V9f/+DzEiFChAgRIkSIECFCxEcgXsWHfOfqmp/XloP5dU0ahwgRU4i7B9xhr75z9f2rwV39e2ccIkRMIe4m593gqolaDSjdl7wkRIj4BMTlzYoH/r5vmuwiRPwlxN2EvSsSK0iFFSHikxAE1wVVkNVCVISICQTZ9E/8PJZ2iBDRQJCAqwq7qj8GfWEcT8VFiGj2J7qDuAuCyYQlG6y4MIoQMYCoirS7gdCgjbwA0uZIhIgpBHlItcHpBAhVQEACaxEiJhBoIj1cEDuLYPoDiRAxgagOiqSGYSroquurIK5dAIoQcQjRGRRtNKbGfHfxEyHiJKIq3Gixlw5vdRo0SxNbhIiNCFJwkZt3wq8UNC+/nUSI2LxOkEmOH1QUep3GvQgR0wiy8HQWwtUDvilkEyFiEpGKtlTwkc1NasyQg5MiREwgUjOwM2h6OIW+WNqNRxEiNiBSUVZNvk7zMl3/OCgQIeIAojOx6Sc1XNLmabl7KkLEQ0SnqUKaLDQUWGrQiBBxGEGaKN2DKalwTM34MtgTIWIIkSYgmfgrgVgKDUSImER0N/npoCOduPSAiwgR0wi6wJFFKIVi9OBwvLcIEYcRKUSrNjKdBZKEdAQiQsQEgoTHnXCYBszVPZfDMxEiHiJI0Ucg3cO7RwtAESIeIKoHVL93/lMTaa6kzZcIEdMIetCKBF5PXxZlcCdCxCCCHmonB9XJy4A08kWImETQEGzlMG4HSsIJESImEGliVcFaChvSQkaQrVRchIhNCFKo0YUqYdPm53EBKELEJkQ10ejmhxzspcXhUiouQsQQgiyGVZBMCr4tnSIRIt6A6CySaVFMRejSiQIRIjYhnjbTafiVFrMjmyIRIjYGBeTgbhp0p7hcbjyKELEJ8Rc/IkSIECFChAgRIkSIeMvnG7llhbKig6KPAAAAAElFTkSuQmCC"},"4":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=s1ZAKG&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC20lEQVR42u3b227DIBRE0fz/T7evVWTmAgYn1c5LpCquWZbwgTn26+cffF4gQIAAAQIECBAgQID4CMRLfP7+5v33o+NHf7scjDhGHQ8CxG7E6ASjE179bvT9PkB3XDI+ECBOIK4m59Vg1ElGE3w0kZtxgADxaYiriS0L0sVxqhiCAPFNiNFgm4KmFpQgQHwiIsG1IHdjmFmIggBxAqEGefJ7W9oBAkSBsOGtmLAqRGtuGNtTcRAgyv5EO4hREJxMWBU4xEE0CBCbEe0J1CJPhc1qsG5zBALEKYRafCUbnCZAUAGB2xyBAHEK0TQMZwtiUwTdBQIB4gRC/SPXMHQFUh2vgrjlBSAIEDchkkGpxokDJ8cvBcogQCwi1MJNhWcNrmnQTE1sECBuREQLrrAxn4ZfLmievjuBAHFznUg3+644qsndNu5BgDiNSArP6AagFoDqJpEEzfXdCQSIGxGucDXwpFmjQrsonAMBYiPCNQOTE6cBwcwFWWo8ggAxgUgCgeTlj6QZ0zzoO/2UDQgQi4hkc5JskJqGfvIwZH13AgHiZkSzCUo3RWlBrBs0IEBsRLjmePpihguV3ebLLRRBgDiJUJMtLY7JBUgCumShCALETkQS8iahWLp5SoslCBBPIZrGetNgTx86SV76AAHiNCKZhK4YNg8wpk17ECCeRCRN9SYcdhsr18SRjU8QIDYjkkZhEno1zfvtC0AQIBYQ6gSuqKXBV9JccZsvECBOI5JNiwsJkka7a0baCwICxEFE8jJGs4BLmy9NOAECxE5E25xPH8xKNlFJ2AwCxGmEm1iqCKYPQbqXPhSySsVBgLgJ0UxodQHcojLZ/CwvAEGAuAmRvvCRNmXSEDoNm0GA+CREUgxVkJYs+G7pFIEA8QCiKZKu8egWoctPFIAAsYBYbaan4dfsAzEgQJxEJIOYfdgx+Z9NSAACxG7EN35AgAABAgQIECBAgADxyOcXNrGlkoWjBNMAAAAASUVORK5CYII="},"5":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=3ou7RF&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC1ElEQVR42u3b0W7jMAxE0fz/T7dPBYrC4lwqMp1d3LwU22ZjHQMypaHy+voPXi8RIkSIECFChAgRIkR8BOJVvNJ7rv7287vfP5eDKT7nahwiREwhVhe4+nf3/X8HuPo8+rkiREwhyOS8mmjVYFcPiHSTqveJEPEpiBVgWZAu/h8tkCJEfDpiNdhOQbv6fXWzRIh4GkFwXVB6MOwsREWImECkIGDq521phwgRDUQMb4sJmwI2+sC4PRUXIaLZn+gOYhUEkwm7LGDw+iJETCCq5ko1kBQKVwFcBy9CxCSCXKTa4HQChCogSJsjESKmEFUTJTXeaUHsFMF0g0SImECkiUgWb+TwCQmhUdAmQsQAYtUEqQaVilcKkHeLnwgRdyKqwrfTPKFBcTXQ9sQWIeIggiy4SADcCb9S0Lz9dBIh4nCdoJMcXShsrujDQoSIaQQpPCTopWEC2SDFxagIETcjqkO7aXGWDvcmQOfgpAgRE4jUDKSH4FOBosEbukEiRNyISIsyupHvNtw7wZoIEZMIsjkhzfrUxCeN/O3GowgRhxHVQa3UlK82RSQU6AQEIkRMIHYO3e6EymnzlRaKIkRMIehmhTbndwIxsukSIWIakb6sQQ5tdSZuKpYiRDyFSIWJLspIKJZuAG3iixBxN2KnCU8biqRJnx4EIkQ8geh8SQMt0mDAnEK7rSaLCBFvIlKjkEK6h3ePLwBFiDiEqC5AmiydjVD1mWnzJULENIIetKJF8p2HRQURIWISQQ6s0MUgKYakkS9CxCSChmD0kDrd8NBmpAgR04g0sdIAUtOdfOmjukY7FRch4gCCLNRIczE13snm5+0FoAgRhxD0Cx9kEJ0QmobNIkR8EoJM3ipIJgu+Y50iESKGEZ0iuRNCk4a8CBETiHeb6TT8SsXslk2RCBEHg4LOZoi8jzRothqPIkQcQvyLLxEiRIgQIUKECBEiRDzy+gYn/kXySdkJ4gAAAABJRU5ErkJggg=="},"6":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=4zWjVh&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAACyklEQVR42u3bQW7DMAxE0dz/0u22KCzOjEQxafG9CVCktp4Bm9JQeX39g+MFAgQIECBAgAABAgSIj0C8iuPnd56+6/ytHExxnuocIEDcRqwusMKuBvH0/86NScYBAsQU4unhrE6eXngHDQLEJyMeT1Zc8Pd5naIJAsRfQawmY0+FT0EqLAgQn4RwcCmogpwUThAgbiOqQU5+Xks7QIAIEDK8LR7YVbGrHuI0YGtJxUGACPsT6SCq8DhZAKkXDAgQ70I4C5bV4KswYRUguEU1rtggQDQg0gW/Knpq0BVQBdggQEwgkkBstyAmRVDdIBAgJhDqQXQmb87mE+clYgVtIEAMIFaTwGpQqnipAHm3+IEAcRNRFTo3cK4GnjZoth5sECAaEc6EywmA3eBL3cCjtxMIEM11wpnUOReqJpVp4x4EiGmEMyAn6E02sjhBc/x2AgGiEaEGpBZQu+GBG6qBADGJUM1ApzloX9zAWjcIBIiLCDUpcxfyacM9CdZAgJhEOIsTNcAkYHM3Q8ZvJxAgmhDVBE41yVUA7YQCSUAAAsQEwmlC7mxMcRZPbtMFBIhJRLLQdx78nUDMWXSBADGFcIKCqsGimi/uA+1uHAYB4jYiXcTsNi7VCyRp5IMAcRuhTuJsUrQXNCKkcyAgQEwhVAMwCYfdgFmFdltNFhAgDhGqUehC0s277RNAECCaENUFnIcvWSBVRU4tvkCAmEYkG62cInnysqggIEBMItTJVgXKabqnzf3ljQUB4iIiCcHSgM15KTjFFgSISYTz4w21EcXdoKs2aLkhHAgQtxHORE01Ht1CqRY/xxNAECCaEM4PPqrP3RDaDZtBgPgkhFMMnSCtmvC1dYpAgBhGJEVSNR7VJPR4RwEIEAeI02a6G345TZr2RREIEI1BgbNxVw06mVxuNx5BgGhC/MUDBAgQIECAAAECBAgQbzm+AafrhbIN276nAAAAAElFTkSuQmCC"},"8":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=nMRu9t&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC0UlEQVR42u3b0W7rIBBFUf//T7evVRTm7CGAnWrn5epWScyyhBnOkOvnH7wuESJEiBAhQoQIESJEPAJxFa+/73l9L/l7HMzLZ9I4RIg4hRhdYHTBd+979/53gxt9jo5DhIhTiGrSjr50hKo+20GLEPFkRDXxKkxaHGcWThEi7kaMirHXSZ4Kx+rhIELE0xAE1wVVkNlCVISIE4hqkCf/3ZZ2iBDRQJCAqwq7qptBHxjbU3ERIpr9ie4gRkEwmbApYCA4ESJ2I6oirVoEadBGHgBpcyRCxCkEmdzVBqcTIFQBQdociRBxClFNpGph6yyInUUw3SARIk4gqoGmhiFtQKaFjzRuRIi4A0EGVTVO0vd0Pj8VKIsQ8SEiHT6pBp5CtCoorgbantgiRCxEkIKLBMCd8CttzKafTiJELF4n6CRPix4pKGnjXoSI0wiy8IwuQJr66UFCQzYRIk4iUmMlTXCyuUmNGXJwUoSIEwjSXCQHb0lAQIK3tAkTIWI3ghZ19GFAG5idYE2EiLsQ5JDI1XylhgvZUIkQcRJBUdX/K3gKBToBgQgRpxDdg4wzoXL67lQoihBxCtE5iEILvm4gRg5MihBxCkEWIRKKVZsn8nd6cFiEiN0IeqiXTPYUiqUbQJv4IkTsRnQuRAaZgjHayBch4k5E90dQpDk/08QhzUcRInYjSKOQBs+dw7vLC0ARIhYhqgvQgJg04lNzhRabIkScQnQOHlaLJSkASWjXOnkmQsQmxMwPomjTvdvcH944ESI2IrohWNr0kACONjpFiLgDkSYWWeRIIJbgneanCBG7EaRQo4dxqxtANj8fF4AiRCxCpGYj+VFUFTSkBY8clhQh4ikIshhWQRop+JZ1ikSIOIzoLJKp8ZiK0KlmvAgRixCfNtNp+JUWsy2bIhEiFgYFpNBLg+4Ul9ONRxEiFiG+8SVChAgRIkSIECFChIhbXr/vk0UBpH6bdwAAAABJRU5ErkJggg=="},"15":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=Hb7dnF&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAACyUlEQVR42u3b0U7DMBBE0f7/T8MTEqqyOzOuvQno5qVQ2jQnkrv2rHl9/YPjBQIECBAgQIAAAQIEiEcgXs3x/pr3n6/e//Pc78fyYi7O210HCBBTiOoDrn5feb66MQ4YBIi7EM7grC70apBfvebq/O51gADxNERZeMTz1Tmdv4EA8VRENRmrJoLVuav3gQDxRISDS0HOF0M6EQUBYgLRXeTk47G0AwSIACHD28UQLfnCOJ6KgwAR9ifSi6iCYGfAlgXM/HwQICYRKhCrBnYSNidFNW6ygACxAeF8SLfASQKELiBQiyMQIKYQSSC2WhCTIqhuEAgQEwhnw4mavDmbT5wQ2graQIAYQKimezcAu0LYBRCrxQ8EiJOIrtA5DcjkBjgNmqWBDQLERoQ14TIGrRt8qRv40bcTCBCb64Q72NRgVrikcQ8CxDTCKTxVIUyDYHeBpG4QCBCnEW7hUptM0vAgmWiCADGFcJqLKnS2P9zAdgsuECAmEGpS1g0+NUF0GpdOsAYCxF0INzhODtVwcRqdIEDcgUiaKk6TxQ0Flho0IEAMIdyNh87GFNWMcSeYIEDciVAD053wpYGYCg1AgJhEdAUnDcqSgetucAEBYhqRbDpJmuzuphO3OQMCxCQiCc3cZr2DU0EBCBB3I9QkLAmH1cKqm2yqBRgIEKcRTqPQgaSbd7dPAEGA2IRIggL3gtONkM7iCwSIaUS60aorjurLQhXRNrgDAWIQ4QTJXfM+2bCimvvljQUB4iBiJQRzJ3/OP3isNHlAgDiJUANLXYCz+Vc1+dWiCwSIaYRb1LrBrxqX7uLn4wkgCBCbEN1Acx67AesUPPcfUECAeALCKYZOkNZN+LZ0ikCAuAGRFMkkhHY3EIMAMYX4tJnuhl+qmB1ZFIEAsTEoSBuQ6nVqMrnceAQBYhPiLx4gQIAAAQIECBAgQIC45fgG8gQFQR2hPDcAAAAASUVORK5CYII="},"16":{"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=5WLRyw&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMQAAADECAAAAADlzdG3AAAC1klEQVR42u3bUW7rMAwF0ex/0+/9ByHvUJbUtBj/tCjs2KeATIpkXv/+wPESIUKECBEiRIgQIULEVyBezfF+zvvvn67/dE75MB+u6Z5DhIhbiOoGFbY7//1ndW13fno+ESJuID4tzgrzBJo+t3oOESK+DVEGnubv1YNXAVKEiN+CqBbsJKBVLwQRIr4VQXBTEHkxTBNRESJuILqHvPnzWLVDhIgBghS4VopokxfG8aq4CBHD/sT0IapCMFmwZQCD9xch4gYiFbVSI4UUxMjn0YUvQsRJxGpDpNvspMYkLViPIrYIEZsQVYK3MyBOgiBp6osQcRrRDYqkhmFK6Lrru0Lc4wRQhIhNCNJkpw2VVEBeDX4iRJxEpOGTFAynQS0ljEsLW4SIjYjJUC5N+lYKxVveTiJEbI4TZJGnjUs3MJ9eFjjhFCHiIIIEnuoG3cImwXFSZBMh4iYiNVbIxj4FrdSYIYOTIkTcQJDm4vShR0OJcCBShIhbCFIQSMW0anOVhuhXNl8iRJxGkM1JGjAhA8Kkkb/ceBQhYjMibU5Wmiy0KLDUoBEh4iAiDSTSL2akonLafKVEUYSIW4jJRj81Z1JgnBToHgc7ESIeIsiAVdrsTxYuHXARIeI2ghSU6WJPRTE6OBw/W4SIw4hUNCNF48kAY3c/AhEh4hYiJWGT4nDaWHVFhbQBEyHiNCI1CmnRi4CuJYAiRDxAdDdIQW26EeqCHC1UiBBxC0E2LasFL7qA0aCLCBEXEWlhkcGTLtGbNPfLf6wIEQcR0yIYbbKQgS0SLEWIuI1IC4s0W+iAbhrQwi8XESIOI0iiRgNVBySbn8cJoAgRmxDdQus2PyRYkYBHv4AiQsQ3IEgw7AYSScK3pVMkQsQPICZBMgXFlISOC8oiRGxEPG2m0+IXDZZbs1gRIjYWCsjgLmlU0uRyufEoQsQmxG88RIgQIUKECBEiRIgQ8SPHf/A05VKfSlmcAAAAAElFTkSuQmCC"}};
 const defaultPath = Number(document.body.dataset.pnca) === 8 ? 8 : 6;
 const lp = location.pathname.endsWith('/milk-prices.html');
 // Restrict the paid search route to this single campaign's price landing page.
 const searchAd = lp && params.get('utm_source') === 'google' && params.get('utm_medium') === 'cpc'
   && params.get('utm_campaign') === 'pnca_milk_search'
   && ['utm_source','utm_medium','utm_campaign'].every(k => params.getAll(k).length === 1);
 if (searchAd) routes[17] = {"url":"https://liff.line.me/2009863602-TvfXMgIf/landing?follow=%40259wztqd&lp=lJnrG6&liff_id=2009863602-TvfXMgIf","png":"data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAMwAAADMCAYAAAA/IkzyAAAAAXNSR0IArs4c6QAAADhlWElmTU0AKgAAAAgAAYdpAAQAAAABAAAAGgAAAAAAAqACAAQAAAABAAAAzKADAAQAAAABAAAAzAAAAAA+G56gAAALxElEQVR4Ae2d0Y5dNw4EM0H+/5cdw08XBeO2G5TuHEu1T8Ml2aRKQ4gHs5t8/fj5n3/8jwQk8EcE/v2jKIMkIIFfBBwYfxEkUBBwYApYhkrAgfF3QAIFAQemgGWoBBwYfwckUBBwYApYhkrAgfF3QAIFAQemgGWoBBwYfwckUBBwYApYhkrAgfF3QAIFAQemgGWoBBwYfwckUBBwYApYhkrAgfF3QAIFAQemgGWoBBwYfwckUBBwYApYhkrgv9UIvr6+Vku+1Uv/SILV/bAe9ad+Hna1HvWTneozn/H0kxf9q+3UT1vPF6YlZvzVBByYq6/fw7cEHJiWmPFXE1j+DUOaq3fItAPTz/rJz/4ZTz/1k3+13up6qb+2XsuH+q3d9t/q+8K0xIy/moADc/X1e/iWgAPTEjP+agLbv2FIt90x0w5M/WSv1kv16Gd98qDN/GRTn3bKb/3Tflmv1dt9PvbnC0Mi2hJ4Q8CBeQNHlwRIwIEhEW0JvCHw8W+YN718xMUdmTtw609Nr9anXqqfzsN86jM/xdN/mu0Lc9qNep6tBByYrXgVP42AA3PajXqerQSO+4bhDk56Uz/1ks1vgFSfeil+qr86v+2f8U+3fWGefkP29ygCDsyjrsNmnk7AgXn6Ddnfowh8/Bsm7eSr6XBHp/60H+azXvK3/bT6qT79bT+Mn9qpn6n+NN8XZkrQ/KsIODBXXbeHnRJwYKYEzb+KwPZvGO7cu+myHndi+tkP/cxn/NSm/qfrs/9Uf+pP9eh/mu0L87QbsZ9HE3BgHn09Nvc0Ag7M027Efh5NYPk3DHfyp52e/XEnZ7/Jz/jd+qzH/lif8fQzn/HJbvNZP+k/ze8L87QbsZ9HE3BgHn09Nvc0Ag7M027Efh5NYPk3DHfa1Tvrbn3eFvtnfdrMp009+lubem0/rJf06Gc+7dRP0kv5rJf0GN/avjAtMeOvJuDAXH39Hr4l4MC0xIy/msDXz53vxycJcCf9cPnlR/30eViPB0o8P52f6rF/2rvPw3rJ9oVJhPRL4IWAA/MCwx8lkAg4MImQfgm8ENj+d5iXWr9+5E66eselHuuxH8bTz/wUz3zGJz36qZf8rMf8qT2tz3z2S/+039X5vjCriap3NAEH5ujr9XCrCTgwq4mqdzSB5d8wpMWdNO2s9O/WS/r0007nYzzPx/wUTz9t6qV69NOmfmtP+2E96tFe3T/r+8KQiLYE3hBwYN7A0SUBEnBgSERbAm8IbP+GSTsl/dxJ2XuKp5/5tFmvzaceberTT5v1d+cnffbDfpnPeNopnn7W+27bF+a7b8D6fxUBB+avui6b/W4CDsx334D1/yoCy79huIOmHZa0Ujz1mU8/9RhPm/n0f7fN87Bf2qlf6jE+6U3zWY96bf0Uz3qt7QvTEjP+agIOzNXX7+FbAg5MS8z4qwks/4YhzelOyZ2W+slm/aRHf5uf4qf+dF7603kY3/aX4lfXT/3Sv9r2hVlNVL2jCTgwR1+vh1tNwIFZTVS9owks/4bhztrSSzvxan/qL52H/VCP/qTX5lOP9ahHO8UnP/WmNs8z1Vud7wuzmqh6RxNwYI6+Xg+3moADs5qoekcTWP4Nk3Ze7qgpnv6U3/rT7ab6zGd9+ls95tNOesmf9Ojffb62X/bDfPY/tX1hpgTNv4qAA3PVdXvYKQEHZkrQ/KsIfPzfD0O6u3dQ6rN+srkTT/VYL+knf9Kjn/0nffqnesxPdqqf8lf7fWFWE1XvaAIOzNHX6+FWE3BgVhNV72gCy/8Ok2ilHXp3PnfiaT/US/1P/aleOk/KZ39TPdajHutNbeqz/lTfF2ZK0PyrCDgwV123h50ScGCmBM2/isDHv2HSTpl20JSfbo/6KZ7+VH+qz3rJZr3UH/WYTz/1UnzKT37q02Y/1Ntt+8LsJqz+UQQcmKOu08PsJuDA7Cas/lEEln/DcOdcTYv63Gmn/rZf1mM++6M/2dSnHu0UTz/rU49+2ozfrc/6rMd+GD+1fWGmBM2/ioADc9V1e9gpAQdmStD8qwh8/P8Pw52zpZ121Kl+6of1WY9+6rXxKZ9+1v90PfbT2uw35fO8KX7q94WZEjT/KgIOzFXX7WGnBByYKUHzryKw/BuGO2jaMVM8/bydpM946qV8xlOvzWc89ZOf9ZNNvRSf/OyX8azH+OSf6jF/te0Ls5qoekcTcGCOvl4Pt5qAA7OaqHpHE1j+vyVbTYs7b9Lnzsx46jGefuYnm3qMb/3sJ+Uzvq3PeOrRZnzqj37q0U87xdPP/qa2L8yUoPlXEXBgrrpuDzsl4MBMCZp/FYHt3zDcQUmXOyfjk596tKf51Ev2p+uxn8RvdX+sx35op/rJz3opnn7209q+MC0x468m4MBcff0eviXgwLTEjL+awPZvGNLlTjndSVM+69Oe9pPqU5/1Uz7jqcd8xrc29Zmf6jH/u+PZ/9T2hZkSNP8qAg7MVdftYacEHJgpQfOvIrD8G6bdYVvaaSdu9RjP/lt/6o/6tFmPNvVTPuOpl2zmt/UYTz3WZzz9tBmf9Jnf2r4wLTHjrybgwFx9/R6+JeDAtMSMv5rA8m8Y0uSO2frb+OkOy3z2n/yMZ//JTvopn372Q33G027zGU892oxv+6PebtsXZjdh9Y8i4MAcdZ0eZjcBB2Y3YfWPIrD8G4Y7aNpR6U90kz71GE/95Gc87Taf/VFvarOfth7z2Q/1UnzyU7+12U+b38b7wrTEjL+agANz9fV7+JaAA9MSM/5qAtv/2cqkm3ZO7rxt/LTeND/1S/2p3fJK9ZIe/Ukv8Uh6bX6KT/0mvy9MIqRfAi8EHJgXGP4ogUTAgUmE9EvghcDyv8O8aG/5sd152/gtTb8RZX9pB2f8G+k/clEv1ac/5Sd/0mvz/+jQgyBfmAE8U+8j4MDcd+eeeEDAgRnAM/U+Atv/DpN2VCJnPP20uePSn/SY38azHm3qtfWo1+avjqce+6Odzs/41TbrT/V9YaYEzb+KgANz1XV72CkBB2ZK0PyrCPz1f4dJOyp37jaevw3MT/rJT/3Wpj7z234Z3+oxPvXH+GSzP+rTn/Ravy9MS8z4qwk4MFdfv4dvCTgwLTHjryaw/O8w302TO23bD3fgpJfik5/9tfHMn9qr61Mv9UfezJ/6U/3k94VJhPRL4IWAA/MCwx8lkAg4MImQfgm8EFj+dxjumC+1tvzIHZd2Ksp+aad8+tv6KZ7+tj/ms9+kx/wUT33azKd+im/9jJ/avjBTguZfRcCBueq6PeyUgAMzJWj+VQSWf8OQXtpRGZ9s7sApnv5pfqvH89NmP62f/ey2U3+pPvNXx5Nn0m/9vjAtMeOvJuDAXH39Hr4l4MC0xIy/msD2bxjSbXfMdudlPdrUYz+tn/q0qU//1Kb+6v7ZH+vRT7uNb/N5Xuavtn1hVhNV72gCDszR1+vhVhNwYFYTVe9oAh//hvk0zekOnXZk6jOeNs/PfNqMp039Np96zKc+45Od8qf1pvmpf/p9YUhEWwJvCDgwb+DokgAJODAkoi2BNwSO/4bhDs2d9w2b37qYT/3fJhX/ZdJj/UL6Vyjz23qMT3r0p37b+KS32u8Ls5qoekcTcGCOvl4Pt5qAA7OaqHpHE/j4Nwx34N10d+/E1Of56J+eN+nTz3rshzbjqcf45Kce7Taf8dRL/TG+tX1hWmLGX03Agbn6+j18S8CBaYkZfzWB7d8w3Cl3027rcSee5qfzsR7jU33m0075rEc76dHPfNopftpvW4/xre0L0xIz/moCDszV1+/hWwIOTEvM+KsJHPfvh7n6Nj38dgK+MNsRW+AkAg7MSbfpWbYTcGC2I7bASQQcmJNu07NsJ+DAbEdsgZMIODAn3aZn2U7AgdmO2AInEXBgTrpNz7KdgAOzHbEFTiLgwJx0m55lOwEHZjtiC5xEwIE56TY9y3YCDsx2xBY4iYADc9JtepbtBByY7YgtcBIBB+ak2/Qs2wk4MNsRW+AkAg7MSbfpWbYTcGC2I7bASQT+B8Lrw6STUODLAAAAAElFTkSuQmCC"};
 const src = searchAd ? 17 : (approved.get(campaign) || (lp && params.get('via')==='milk-guide' ? 8 : defaultPath));
 const route = routes[src];
 const refreshLinks = root => {
   root.querySelectorAll('[data-pnca-add], footer a[href]').forEach(el => {
     if (!el.hasAttribute('data-pnca-add') && el.href !== routes[6].url && el.href !== routes[8].url) return;
     // The delivery notice form is in the price-list welcome, not the article welcome.
     const mail = lp && src === 8 && el.closest('#mail-notice');
     el.href = (mail ? routes[6] : route).url;
     el.rel = 'noreferrer';
   });
   root.querySelectorAll('[data-pnca-qr]').forEach(el => {el.src=route.png});
   root.querySelectorAll('a[href*="milk-"]').forEach(el => {
     const url = new URL(el.href,location.href);
     if(url.origin!==location.origin || !/\/milk-[a-z0-9-]+\.html$/.test(url.pathname)) return;
     if(approved.has(campaign)){
       url.searchParams.set('utm_source',params.get('utm_source'));
       url.searchParams.set('utm_medium',params.get('utm_medium'));
     } else if(src===8 && url.pathname.endsWith('/milk-prices.html')) url.searchParams.set('via','milk-guide');
     el.href=url.href;
   });
 };
 refreshLinks(document);
 document.querySelectorAll('template[data-day]').forEach(t=>refreshLinks(t.content));
 document.querySelectorAll('[data-until]').forEach(el=>{if(Date.now()>=Date.parse(el.dataset.until))el.hidden=true});
 const bar=document.querySelector('.pc-dock'), spot=document.querySelector('.visit-spot, .visit-buttons') || document.querySelector('.pc-pair'), end=document.querySelector('footer');
 if(bar && spot){
   const show=()=>{
     bar.hidden=spot.getBoundingClientRect().bottom>4 || (!!end && end.getBoundingClientRect().top<innerHeight) || !!(document.activeElement && /INPUT|TEXTAREA|SELECT/.test(document.activeElement.nodeName));
     document.body.classList.toggle('pc-pad',!bar.hidden);
   };
   let busy=false;
   const later=()=>{if(!busy){busy=true;requestAnimationFrame(()=>{busy=false;show()})}};
   ['scroll','resize','pageshow','focusin','focusout'].forEach(name=>window.addEventListener(name,later,{passive:true}));
   show();
 }
 document.querySelectorAll('[data-message]').forEach(button=>{
   button.setAttribute('aria-expanded','false');
   document.getElementById(button.getAttribute('aria-controls')).hidden=true;
   button.addEventListener('click',()=>{
     const panel=document.getElementById(button.getAttribute('aria-controls'));
     const group=button.closest('.pc-faq');
     if(!panel||!group)return;
     const wasOpen=button.getAttribute('aria-expanded')==='true';
     for(const b of group.querySelectorAll('[data-message]')){
       b.setAttribute('aria-expanded','false');
       document.getElementById(b.getAttribute('aria-controls')).hidden=true;
     }
     if(!wasOpen){
       panel.textContent=button.dataset.message;
       button.setAttribute('aria-expanded','true');panel.hidden=false;
     }
   });
 });
 document.querySelectorAll('[data-pc-search]').forEach(widget=>{
   const list=Array.from(widget.querySelectorAll('[data-match]')),summary=widget.querySelector('output'),field=widget.querySelector('input');
   if(!list.length || !field || !summary)return;
   const fmt=s=>s.normalize('NFKC').replaceAll('﨑','崎').replaceAll('曾','曽').toLowerCase().replace(/[\s‐‑\-－.]+/g,'');
   const refresh=()=>{
     const q=fmt(field.value);let n=0;
     for(const row of list){
       const ok=!q || fmt(row.dataset.match+row.textContent).includes(q);
       row.hidden=!ok;if(ok)n++;
     }
     summary.textContent=!q?'全'+list.length+'件':n?n+'件の候補':'一致する候補がありません。入力を短くしてみてください。絵柄が分からないままでも店頭へお持ちいただけます。';
   };
   widget.querySelector('button').addEventListener('click',()=>{field.value='';refresh();field.focus()});
   widget.querySelector('.pc-fields').hidden=false;
   field.addEventListener('input',refresh);refresh();
 });
})();

(()=>{
  'use strict';
  const $ = sel => document.querySelector(sel);
  const all = sel => Array.from(document.querySelectorAll(sel));
  const tabs = all('.tabs a');
  const panels = all('.member');
  function showMember() {
    const target = document.getElementById(location.hash.slice(1));
    const member = target && target.closest('.member');
    if (!member && tabs.some(t => t.hasAttribute('aria-current'))) return;
    const choice = Math.max(0,panels.indexOf(member));
    panels.forEach((el,i) => {
      el.hidden = i !== choice;
      if (i === choice) tabs[i].setAttribute('aria-current','true');
      else tabs[i].removeAttribute('aria-current');
    });
  }
  tabs.forEach(tab => tab.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    history.replaceState(null,'',tab.hash);
    showMember();
  }));
  showMember();
  const findCard = () => {
    showMember();
    const target = document.getElementById(location.hash.slice(1));
    if (target && target.closest('.member')) target.scrollIntoView({block:'start'});
  };
  window.addEventListener('hashchange',findCard);
  document.addEventListener('DOMContentLoaded',findCard,{once:true});
  const form = $('#bulk-form');
  if (form) {
    const shop = $('#store'), total = $('#amount'), repeated = $('#repeat'), day = $('#day');
    const localDay = () => new Date(Date.now()+9*3600*1000).toISOString().slice(0,10);
    const hint = $('#date-hint');
    const subgroup = $('#copies'), entry = $('#copies-entry'), copyHint = $('#copies-hint');
    // Older HTML can still be cached when the shared script changes.
    function checkCopies() {
      const single = Number(total.value) === 1;
      if (single) repeated.value = '';
      repeated.disabled = single;
      if (!subgroup) return;
      const askCount = !single && repeated.value === '同じ柄が複数あります';
      entry.hidden = !askCount;
      subgroup.disabled = !askCount;
      subgroup.max = total.value || '99999';
      const n = Number(subgroup.value);
      const invalid = askCount && !!subgroup.value && (!Number.isInteger(n) || n<2 || n>Number(subgroup.max));
      copyHint.hidden = !invalid;
      subgroup.setCustomValidity(invalid ? copyHint.textContent : '');
      subgroup.setAttribute('aria-invalid', String(invalid));
    }
    function checkDate() {
      day.min = localDay();
      const d = day.value;
      const closeShibuya = d >= '2026-12-31' && d <= '2027-01-03';
      const closeOkubo = d >= '2026-12-29' && d <= '2027-01-02';
      const both = closeOkubo && closeShibuya;
      const closed = both || (shop.value === '渋谷店' && closeShibuya) || (shop.value === '新大久保店' && closeOkubo);
      const warn = !shop.value && (closeShibuya || closeOkubo);
      const reason = (both ? '両店舗とも' : (closeShibuya ? '渋谷店' : '新大久保店')+'は')+'この日はお休みです。';
      let note = '';
      if (d && d < day.min) note = '来店希望日は今日以降でお選びください。';
      else if (closed) note = reason+'別の日を選ぶか、日付を空欄にしてください。';
      else if (warn) note = reason+(closeOkubo ? '渋谷店' : '新大久保店')+'の受付時間を下の店舗案内でご確認ください。';
      hint.hidden = !note;
      hint.textContent = note;
      hint.classList.toggle('info',!!note && !closed && !!warn && d >= day.min);
      day.setCustomValidity((closed || (d && d < day.min)) ? note : '');
      return warn && !both ? (closeOkubo ? '渋谷店' : '新大久保店') : '';
    }
    function checkFields() { checkCopies(); checkDate(); }
    for (const name of ['input','change','focusin']) form.addEventListener(name,checkFields);
    window.addEventListener('pageshow', checkFields);
    checkFields();

    const view=$('#local-count');
    const result=()=>{
      checkFields();
      const n=total.valueAsNumber;
      const k=subgroup && !subgroup.disabled ? subgroup.valueAsNumber : 0;
      const same=repeated.value==='同じ柄が複数あります';
      const extra=form.querySelectorAll('[type=checkbox]:checked').length;
      let line='おおよその枚数でも大丈夫です。';
      if(!total.validity.valid) line='合計は1〜99,999枚の整数で入力してください。';
      else if(subgroup && !subgroup.validity.valid) line='同じ柄の枚数をもう一度確認してください。';
      else if(n){
        line='トレカ '+n+'枚。';
        if(same&&k) line+=n===k?'すべて同じ柄です。':'同じ柄 '+k+'枚、残り '+(n-k)+'枚です。';
        line+='店頭には写真やLINE登録なしでお持ちいただけます。';
        if(n>=50) line+='M!LK・超特急の公式品が合計50点以上なら、事前にLINEで写真相談もできます。';
      }
      if(extra){
        line+='生写真やグッズは種類ごとに分けると、店頭での確認がスムーズです。';
        if(!(n>=50))line+='写真相談はM!LK・超特急の公式トレカ・生写真・公式グッズを合計50点から。';
      }
      view.textContent=line;
    };
    form.addEventListener('submit',ev=>{ev.preventDefault();result()});
    for(const event of ['input','change']) form.addEventListener(event,result);
    window.addEventListener('pageshow',result);
    result();form.hidden=false;
  }
})();
/* Display two shelf photos only when the corresponding pair of PNCA price links is available. */
(()=>{
 'use strict';
 const block=document.querySelector('body.pc-edition .pc-compare');
 if(!block || block.querySelector('.pn-shelfshot'))return;
 const byCode=code=>block.querySelector('.pc-prices a[href$="#card-'+code+'"]');
 const cards=[byCode('L1-4'),byCode('L6-4')];
 if(cards.some(card=>!card)||!cards[0].textContent.includes('花束')||!cards[1].textContent.includes('羽'))return;
 const label=block.querySelector('.pc-over');
 const saved=label&&label.textContent;
 const pictures=[
  ['milk-white-bouquet.svg','PNCAの売り場。中央の白シャツのトレカは、手前に小さな花の束が見えます。'],
  ['milk-white-feather.svg','同じ売り場の中央の1枚。左手前に白い羽があり、上着には花柄があります。']
 ];
 let failed=false;
 const slots=cards.map((link,i)=>{
   const frame=document.createElement('span');
   const img=document.createElement('img');
   frame.className='pn-shelfshot';
   img.alt=pictures[i][1];img.width=720;img.height=1280;img.decoding='async';
   img.fetchPriority='high';
   frame.append(img);
   return {link,frame,img,text:link.querySelector('u'),initial:link.querySelector('u')?.textContent};
 });
 const restore=()=>{
   failed=true;
   for(const slot of slots){
     slot.frame.remove();
     if(slot.text)slot.text.textContent=slot.initial;
   }
   if(label)label.textContent=saved;
 };
 if(label)label.textContent='PNCAの売り場で撮影　/　各写真の中央の1枚';
 slots.forEach(({link,frame,img,text},i)=>{
    if(failed)return;
    link.prepend(frame);
    if(text)text.textContent='価格表で見る →';
    img.addEventListener('error',restore,{once:true});
    img.src=pictures[i][0];
 });
})();

(() => {
 const box=document.querySelector('#mail-photo .mailSum');
 if(!box)return;
 function count(){
   const raw=Array.from(box.querySelectorAll('input'),el=>el.value.trim().replace(/[０-９]/g,c=>String.fromCharCode(c.charCodeAt(0)-65248)));
   const total=Number(raw[0])+Number(raw[1]);
   box.querySelector('output').textContent=!raw.every(t=>/^[0-9]{0,7}$/.test(t))?'0以上の整数を7桁以内で入力してください。':
     !raw.some(Boolean)?'点数はこの画面でのみ計算します。':
     '合計'+total+'点。'+(total>=50?'写真相談の対象です。売りたいものの全体写真1枚と、およその点数をLINEでお送りください。':'写真相談まであと'+(50-total)+'点です。');
 }
 box.addEventListener('input',count);window.addEventListener('pageshow',count);count();
})();

/* Reading layout for dated M!LK articles. The links and forms are the original nodes. */
;(()=>{
 'use strict';
 const b=document.body;
 if(!b?.matches('body.pc-edition[data-pnca="8"]')||!/^\/guides\/milk-[a-z0-9-]+\.html$/.test(location.pathname))return;
 const intro=b.querySelector('article .pc-cover .pc-intro'),time=intro?.querySelector('.pc-meta time'),day=time?.dateTime;
 if(!day||day<'2026-12-31'||day>'2027-01-31'||b.classList.contains('pn-reading'))return;
 const lead=b.querySelector('.pc-answers>.pc-lead'),chapters=Array.from(b.querySelectorAll('.pc-text>.pc-chapter[id]>h2'));
 if(!lead||!chapters.length||!intro.querySelector('h1'))return;
 const make=(tag,text)=>{const e=document.createElement(tag);if(text)e.textContent=text;return e};
 const panel=make('nav'),list=make('ul');
 panel.setAttribute('aria-label','この記事の目次');
 panel.className='pn-index';
 for(const h of chapters){
   const copy=h.cloneNode(true);
   copy.querySelector('em')?.remove();
   const li=make('li'),link=make('a',copy.textContent.trim());
   link.href='#'+h.parentElement.id;
   li.append(link);list.append(li);
 }
 panel.append(make('b','この記事でわかること'),list);
 time.textContent=day.replace(/^(\d{4})-(\d{2})-(\d{2})$/,'$1年$2月$3日');
 intro.append(time);
 lead.after(panel);
 b.classList.add('pn-reading');
})();
