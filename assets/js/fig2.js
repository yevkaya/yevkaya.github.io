/* Fig. 2: compact card (the dictionary in one picture) and the detailed view that opens out of it:
   six entries of the dictionary, each with one parameter that the explorer sweeps and the reader can drag. */
(function () {
  var card = document.getElementById('f2x'), ov = document.getElementById('f2d');
  if (!card || !ov) return;
  document.body.appendChild(ov);                        // out of every transformed or size-contained ancestor
  var SPEC = [{"x":{"lo":0.05,"hi":2000.0,"log":true},"y":{"lo":0.12,"hi":2.6,"log":true}},{"x":{"lo":0.2,"hi":3.0,"log":false},"y":{"lo":0.0,"hi":5.5,"log":false}},{"x":{"lo":1.0,"hi":8.0,"log":false},"y":{"lo":-6.0,"hi":34.0,"log":false}},{"x":{"lo":0.05,"hi":400.0,"log":true},"y":{"lo":0.0,"hi":16.0,"log":false}},{"x":{"lo":0.75,"hi":3.0,"log":false},"y":{"lo":0.0,"hi":190.0,"log":false}},{"x":{"lo":0.03,"hi":1.5,"log":false},"y":{"lo":0.0,"hi":1.1,"log":false}}], RT = {"S":[0.0,0.03926,0.07846,0.11754,0.15643,0.19509,0.23345,0.27144,0.30902,0.34612,0.38268,0.41866,0.45399,0.48862,0.5225,0.55557,0.58779,0.61909,0.64945,0.6788,0.70711,0.73432,0.76041,0.78532,0.80902,0.83147,0.85264,0.8725,0.89101,0.90814,0.92388,0.93819,0.95106,0.96246,0.97237,0.98079,0.98769,0.99307,0.99692,0.99923,1.0],"lt":[0.03,0.06062,0.09125,0.12187,0.1525,0.18312,0.21375,0.24437,0.275,0.30563,0.33625,0.36687,0.3975,0.42812,0.45875,0.48938,0.52,0.55063,0.58125,0.61188,0.6425,0.67313,0.70375,0.73438,0.765,0.79563,0.82625,0.85687,0.8875,0.91813,0.94875,0.97937,1.01,1.04062,1.07125,1.10187,1.1325,1.16312,1.19375,1.22437,1.255,1.28563,1.31625,1.34688,1.3775,1.40813,1.43875,1.46938,1.5],"q":[0.1092842,0.220685,0.3311179,0.4385909,0.5398426,0.6310997,0.7094588,0.7738925,0.8251899,0.8651954,0.8960461,0.9197217,0.9378737,0.9518078,0.9625289,0.9708008,0.9772012,0.9821672,0.9860299,0.9890413,0.9913937,0.9932346,0.9946773,0.9958094,0.9966988,0.9973981,0.9979485,0.9983818,0.9987233,0.9989925,0.9992047,0.9993722,0.9995043,0.9996086,0.9996909,0.9997559,0.9998072,0.9998477,0.9998797,0.999905,0.9999249,0.9999407,0.9999532,0.999963,0.9999708,0.9999769,0.9999818,0.9999856,0.9999886],"r":[0.05331,0.1077,0.1619,0.21553,0.2679,0.31814,0.36534,0.40884,0.44836,0.4839,0.51572,0.54418,0.56966,0.59256,0.6132,0.6319,0.6489,0.66443,0.67867,0.69178,0.70389,0.71512,0.72555,0.73527,0.74435,0.75285,0.76083,0.76834,0.77541,0.78207,0.78837,0.79433,0.79998,0.80534,0.81044,0.81528,0.81989,0.82429,0.82848,0.83249,0.83632,0.83998,0.84349,0.84685,0.85007,0.85317,0.85614,0.859,0.86175],"xs":[[1.0,1.0,1.0,0.9999,0.9997,0.9992,0.9983,0.9969,0.9947,0.9917,0.9876,0.9822,0.9753,0.9669,0.9566,0.9444,0.9302,0.9138,0.8953,0.8744,0.8512,0.8257,0.7979,0.7678,0.7355,0.701,0.6644,0.6259,0.5854,0.5431,0.4992,0.4538,0.407,0.3589,0.3097,0.2595,0.2086,0.157,0.105,0.0526,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9992,0.9983,0.9969,0.9947,0.9917,0.9876,0.9822,0.9753,0.9669,0.9566,0.9445,0.9303,0.9139,0.8953,0.8745,0.8513,0.8258,0.798,0.7679,0.7356,0.7011,0.6646,0.626,0.5855,0.5433,0.4994,0.4539,0.4071,0.359,0.3098,0.2596,0.2087,0.1571,0.105,0.0526,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9992,0.9983,0.9969,0.9947,0.9917,0.9876,0.9822,0.9754,0.967,0.9568,0.9446,0.9305,0.9141,0.8956,0.8748,0.8517,0.8262,0.7985,0.7684,0.7362,0.7017,0.6652,0.6266,0.5862,0.5439,0.5,0.4545,0.4077,0.3595,0.3103,0.2601,0.209,0.1573,0.1052,0.0527,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9992,0.9983,0.9969,0.9948,0.9918,0.9877,0.9824,0.9756,0.9672,0.9571,0.9451,0.931,0.9148,0.8963,0.8757,0.8527,0.8273,0.7997,0.7698,0.7376,0.7033,0.6668,0.6283,0.5879,0.5456,0.5017,0.4561,0.4092,0.3609,0.3115,0.2611,0.2099,0.158,0.1056,0.0529,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9992,0.9983,0.9969,0.9949,0.9919,0.9879,0.9827,0.976,0.9678,0.9578,0.9459,0.932,0.916,0.8978,0.8774,0.8546,0.8296,0.8022,0.7725,0.7405,0.7063,0.67,0.6316,0.5912,0.549,0.505,0.4594,0.4122,0.3637,0.3141,0.2633,0.2117,0.1594,0.1066,0.0534,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9992,0.9984,0.997,0.995,0.9921,0.9882,0.9831,0.9766,0.9686,0.9588,0.9472,0.9337,0.918,0.9002,0.8801,0.8578,0.8331,0.8061,0.7768,0.7452,0.7114,0.6753,0.6371,0.5968,0.5546,0.5105,0.4647,0.4173,0.3685,0.3183,0.2671,0.2148,0.1618,0.1082,0.0542,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9992,0.9984,0.9971,0.9952,0.9924,0.9886,0.9837,0.9775,0.9697,0.9603,0.9491,0.9359,0.9208,0.9035,0.8839,0.8622,0.8381,0.8117,0.783,0.7519,0.7185,0.6828,0.6449,0.6048,0.5627,0.5185,0.4725,0.4248,0.3754,0.3246,0.2725,0.2194,0.1653,0.1106,0.0554,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9993,0.9985,0.9973,0.9954,0.9928,0.9892,0.9845,0.9785,0.971,0.962,0.9513,0.9387,0.9241,0.9074,0.8886,0.8676,0.8442,0.8186,0.7906,0.7602,0.7274,0.6923,0.6548,0.6151,0.5731,0.5289,0.4827,0.4345,0.3846,0.3329,0.2798,0.2254,0.17,0.1138,0.057,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9993,0.9986,0.9974,0.9956,0.9931,0.9897,0.9853,0.9796,0.9725,0.9639,0.9537,0.9417,0.9278,0.9118,0.8938,0.8736,0.8512,0.8264,0.7992,0.7697,0.7377,0.7033,0.6665,0.6272,0.5855,0.5414,0.495,0.4464,0.3958,0.3432,0.2889,0.233,0.1759,0.1178,0.0591,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9993,0.9987,0.9976,0.9959,0.9935,0.9903,0.9861,0.9807,0.974,0.9659,0.9562,0.9448,0.9316,0.9164,0.8993,0.88,0.8584,0.8346,0.8085,0.7799,0.7489,0.7154,0.6793,0.6406,0.5993,0.5554,0.509,0.4601,0.4088,0.3552,0.2995,0.242,0.183,0.1227,0.0616,0.0],[1.0,1.0,1.0,0.9999,0.9997,0.9994,0.9987,0.9977,0.9961,0.9939,0.9909,0.9869,0.9818,0.9755,0.9679,0.9587,0.9479,0.9354,0.921,0.9047,0.8863,0.8658,0.843,0.8179,0.7904,0.7604,0.7279,0.6927,0.6548,0.6141,0.5706,0.5243,0.4752,0.4233,0.3687,0.3117,0.2524,0.1911,0.1283,0.0644,0.0],[1.0,1.0,1.0,0.9999,0.9998,0.9994,0.9988,0.9978,0.9964,0.9943,0.9914,0.9877,0.9829,0.977,0.9697,0.9611,0.9509,0.9391,0.9254,0.91,0.8925,0.873,0.8512,0.8272,0.8009,0.772,0.7405,0.7063,0.6693,0.6294,0.5865,0.5405,0.4914,0.439,0.3836,0.3252,0.264,0.2003,0.1347,0.0677,0.0],[1.0,1.0,1.0,0.9999,0.9998,0.9995,0.9989,0.998,0.9966,0.9946,0.9919,0.9884,0.9839,0.9783,0.9715,0.9633,0.9537,0.9425,0.9296,0.915,0.8984,0.8798,0.8591,0.8362,0.811,0.7832,0.7529,0.7199,0.6839,0.6449,0.6028,0.5572,0.5082,0.4557,0.3995,0.3398,0.2767,0.2106,0.1419,0.0714,0.0],[1.0,1.0,1.0,0.9999,0.9998,0.9995,0.9989,0.9981,0.9968,0.9949,0.9924,0.989,0.9848,0.9795,0.9731,0.9654,0.9563,0.9457,0.9335,0.9196,0.9039,0.8863,0.8666,0.8447,0.8206,0.794,0.7649,0.733,0.6982,0.6603,0.619,0.5742,0.5256,0.473,0.4163,0.3555,0.2905,0.2218,0.1499,0.0756,0.0],[1.0,1.0,1.0,0.9999,0.9998,0.9995,0.999,0.9982,0.9969,0.9952,0.9928,0.9897,0.9857,0.9807,0.9746,0.9673,0.9587,0.9487,0.9372,0.924,0.9091,0.8923,0.8736,0.8528,0.8297,0.8043,0.7763,0.7457,0.712,0.6752,0.635,0.591,0.543,0.4907,0.4337,0.372,0.3054,0.2341,0.1587,0.0802,0.0],[1.0,1.0,1.0,0.9999,0.9998,0.9995,0.9991,0.9983,0.9971,0.9955,0.9932,0.9902,0.9864,0.9817,0.976,0.9691,0.9609,0.9514,0.9405,0.928,0.9138,0.8979,0.8801,0.8602,0.8383,0.814,0.7872,0.7577,0.7253,0.6897,0.6506,0.6076,0.5604,0.5085,0.4516,0.3892,0.3211,0.2472,0.1683,0.0853,0.0],[1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9991,0.9984,0.9973,0.9957,0.9935,0.9907,0.9871,0.9827,0.9772,0.9707,0.963,0.9539,0.9436,0.9317,0.9182,0.9031,0.8861,0.8672,0.8462,0.823,0.7973,0.769,0.7378,0.7034,0.6655,0.6237,0.5775,0.5263,0.4696,0.4069,0.3375,0.2613,0.1787,0.0908,0.0],[1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9992,0.9985,0.9974,0.9959,0.9939,0.9912,0.9878,0.9836,0.9784,0.9722,0.9648,0.9563,0.9464,0.9351,0.9223,0.9078,0.8917,0.8736,0.8536,0.8314,0.8068,0.7797,0.7497,0.7165,0.6799,0.6392,0.5941,0.5438,0.4877,0.4249,0.3546,0.2763,0.19,0.097,0.0],[1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9992,0.9985,0.9975,0.9961,0.9942,0.9916,0.9884,0.9844,0.9794,0.9735,0.9665,0.9584,0.949,0.9382,0.926,0.9122,0.8968,0.8796,0.8604,0.8392,0.8156,0.7896,0.7608,0.7289,0.6935,0.6541,0.6102,0.5609,0.5056,0.443,0.3721,0.292,0.2022,0.1037,0.0],[1.0,1.0,1.0,1.0,0.9998,0.9996,0.9992,0.9986,0.9976,0.9963,0.9945,0.992,0.9889,0.9851,0.9804,0.9748,0.9681,0.9603,0.9513,0.9411,0.9294,0.9163,0.9015,0.8851,0.8667,0.8464,0.8239,0.7989,0.7712,0.7405,0.7063,0.6682,0.6255,0.5775,0.5231,0.4611,0.39,0.3084,0.2151,0.1111,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9996,0.9993,0.9987,0.9978,0.9965,0.9947,0.9924,0.9894,0.9858,0.9813,0.9759,0.9695,0.9621,0.9535,0.9437,0.9326,0.92,0.9059,0.8902,0.8726,0.8531,0.8315,0.8075,0.7809,0.7514,0.7184,0.6816,0.6402,0.5934,0.5401,0.4789,0.408,0.3253,0.2289,0.1191,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9993,0.9987,0.9979,0.9966,0.9949,0.9927,0.9899,0.9864,0.9821,0.9769,0.9709,0.9637,0.9555,0.9461,0.9355,0.9234,0.9099,0.8948,0.878,0.8593,0.8386,0.8156,0.79,0.7615,0.7298,0.6942,0.6541,0.6087,0.5566,0.4964,0.4259,0.3425,0.2435,0.1277,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9993,0.9988,0.9979,0.9968,0.9951,0.993,0.9903,0.987,0.9828,0.9779,0.9721,0.9653,0.9574,0.9484,0.9382,0.9266,0.9137,0.8992,0.8831,0.8651,0.8452,0.8231,0.7985,0.7711,0.7405,0.7061,0.6673,0.6232,0.5725,0.5134,0.4437,0.3601,0.2587,0.1372,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9994,0.9988,0.998,0.9969,0.9953,0.9933,0.9907,0.9875,0.9835,0.9788,0.9732,0.9667,0.9591,0.9505,0.9407,0.9296,0.9171,0.9032,0.8877,0.8705,0.8513,0.83,0.8063,0.78,0.7504,0.7173,0.6798,0.637,0.5876,0.5299,0.4612,0.3777,0.2746,0.1473,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9994,0.9989,0.9981,0.997,0.9955,0.9936,0.9911,0.988,0.9842,0.9796,0.9743,0.968,0.9607,0.9524,0.943,0.9323,0.9204,0.907,0.8921,0.8755,0.857,0.8365,0.8137,0.7883,0.7598,0.7278,0.6915,0.65,0.602,0.5457,0.4782,0.3953,0.2909,0.1582,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9994,0.9989,0.9982,0.9971,0.9957,0.9938,0.9914,0.9884,0.9848,0.9804,0.9752,0.9692,0.9622,0.9542,0.9451,0.9349,0.9233,0.9105,0.8961,0.8801,0.8623,0.8426,0.8206,0.796,0.7686,0.7376,0.7025,0.6623,0.6158,0.5609,0.4947,0.4126,0.3075,0.1699,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9994,0.999,0.9982,0.9972,0.9959,0.994,0.9917,0.9889,0.9853,0.9811,0.9761,0.9703,0.9636,0.9559,0.9471,0.9372,0.9261,0.9137,0.8999,0.8844,0.8673,0.8482,0.827,0.8033,0.7768,0.7469,0.7129,0.674,0.6288,0.5753,0.5106,0.4297,0.3244,0.1823,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9994,0.999,0.9983,0.9973,0.996,0.9943,0.992,0.9892,0.9859,0.9818,0.977,0.9714,0.9649,0.9574,0.949,0.9394,0.9287,0.9167,0.9034,0.8885,0.8719,0.8535,0.833,0.8101,0.7845,0.7555,0.7227,0.685,0.6411,0.5891,0.5259,0.4463,0.3413,0.1954,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9995,0.999,0.9984,0.9974,0.9961,0.9944,0.9923,0.9896,0.9863,0.9824,0.9778,0.9723,0.9661,0.9589,0.9507,0.9415,0.9311,0.9196,0.9067,0.8923,0.8763,0.8585,0.8387,0.8165,0.7917,0.7637,0.7319,0.6953,0.6528,0.6022,0.5406,0.4625,0.3582,0.2092,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9997,0.9995,0.9991,0.9984,0.9975,0.9963,0.9946,0.9926,0.99,0.9868,0.983,0.9785,0.9732,0.9672,0.9602,0.9523,0.9434,0.9334,0.9222,0.9097,0.8958,0.8803,0.8631,0.8439,0.8225,0.7985,0.7714,0.7405,0.7051,0.6638,0.6146,0.5546,0.4781,0.3749,0.2235,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9995,0.9991,0.9985,0.9976,0.9964,0.9948,0.9928,0.9903,0.9872,0.9835,0.9792,0.9741,0.9682,0.9615,0.9539,0.9452,0.9355,0.9247,0.9126,0.8991,0.8842,0.8675,0.8489,0.8281,0.8048,0.7786,0.7487,0.7143,0.6742,0.6264,0.5679,0.4932,0.3913,0.2384,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9995,0.9991,0.9985,0.9977,0.9965,0.995,0.993,0.9906,0.9876,0.984,0.9798,0.9749,0.9692,0.9627,0.9553,0.9469,0.9375,0.927,0.9153,0.9023,0.8877,0.8716,0.8536,0.8334,0.8109,0.7854,0.7564,0.723,0.6841,0.6376,0.5807,0.5076,0.4073,0.2536,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9995,0.9991,0.9986,0.9977,0.9966,0.9951,0.9932,0.9909,0.988,0.9845,0.9804,0.9757,0.9701,0.9638,0.9566,0.9485,0.9394,0.9292,0.9179,0.9052,0.8911,0.8754,0.858,0.8384,0.8165,0.7918,0.7636,0.7312,0.6934,0.6482,0.5928,0.5214,0.4229,0.269,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9995,0.9992,0.9986,0.9978,0.9967,0.9953,0.9934,0.9911,0.9883,0.985,0.981,0.9764,0.971,0.9649,0.9579,0.95,0.9412,0.9313,0.9203,0.908,0.8943,0.8791,0.8621,0.8431,0.8219,0.7978,0.7705,0.739,0.7022,0.6583,0.6043,0.5347,0.4381,0.2846,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9992,0.9986,0.9979,0.9968,0.9954,0.9936,0.9914,0.9887,0.9854,0.9816,0.977,0.9718,0.9659,0.9591,0.9515,0.9429,0.9333,0.9225,0.9106,0.8973,0.8825,0.866,0.8476,0.8269,0.8036,0.777,0.7464,0.7106,0.6678,0.6152,0.5473,0.4527,0.3003,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9992,0.9987,0.9979,0.9969,0.9955,0.9938,0.9916,0.989,0.9858,0.9821,0.9777,0.9726,0.9668,0.9602,0.9528,0.9445,0.9351,0.9247,0.9131,0.9001,0.8858,0.8697,0.8518,0.8317,0.809,0.7831,0.7533,0.7185,0.6769,0.6256,0.5594,0.4668,0.3158,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9992,0.9987,0.998,0.997,0.9956,0.994,0.9919,0.9893,0.9862,0.9825,0.9783,0.9734,0.9677,0.9613,0.9541,0.946,0.9369,0.9267,0.9154,0.9028,0.8888,0.8732,0.8558,0.8362,0.8141,0.7889,0.7599,0.726,0.6855,0.6355,0.5709,0.4803,0.3312,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9993,0.9987,0.998,0.997,0.9958,0.9941,0.9921,0.9896,0.9866,0.983,0.9789,0.9741,0.9686,0.9623,0.9553,0.9474,0.9385,0.9286,0.9176,0.9054,0.8918,0.8766,0.8596,0.8405,0.819,0.7945,0.7662,0.7332,0.6937,0.645,0.5819,0.4933,0.3463,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9993,0.9988,0.9981,0.9971,0.9959,0.9943,0.9923,0.9898,0.9869,0.9834,0.9794,0.9747,0.9694,0.9633,0.9564,0.9487,0.9401,0.9305,0.9197,0.9078,0.8945,0.8797,0.8632,0.8446,0.8236,0.7997,0.7722,0.74,0.7015,0.654,0.5924,0.5058,0.3611,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9993,0.9988,0.9981,0.9972,0.996,0.9944,0.9925,0.9901,0.9872,0.9839,0.9799,0.9754,0.9701,0.9642,0.9575,0.95,0.9416,0.9322,0.9217,0.9101,0.8972,0.8827,0.8666,0.8485,0.828,0.8047,0.7778,0.7464,0.7089,0.6625,0.6024,0.5177,0.3755,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9993,0.9988,0.9982,0.9973,0.9961,0.9945,0.9926,0.9903,0.9875,0.9842,0.9804,0.976,0.9709,0.9651,0.9586,0.9512,0.943,0.9339,0.9237,0.9123,0.8997,0.8856,0.8698,0.8521,0.8322,0.8094,0.7832,0.7526,0.7159,0.6707,0.612,0.5292,0.3895,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9993,0.9989,0.9982,0.9973,0.9962,0.9947,0.9928,0.9906,0.9878,0.9846,0.9809,0.9765,0.9716,0.9659,0.9595,0.9524,0.9444,0.9354,0.9255,0.9144,0.902,0.8883,0.8729,0.8557,0.8362,0.814,0.7884,0.7585,0.7227,0.6785,0.6211,0.5401,0.4031,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9993,0.9989,0.9983,0.9974,0.9963,0.9948,0.993,0.9908,0.9881,0.985,0.9813,0.9771,0.9722,0.9667,0.9605,0.9535,0.9457,0.9369,0.9272,0.9164,0.9043,0.8909,0.8759,0.859,0.84,0.8183,0.7933,0.7641,0.7291,0.6859,0.6299,0.5507,0.4162,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9996,0.9994,0.9989,0.9983,0.9975,0.9963,0.9949,0.9931,0.991,0.9884,0.9853,0.9817,0.9776,0.9729,0.9675,0.9614,0.9545,0.9469,0.9384,0.9289,0.9183,0.9065,0.8934,0.8787,0.8622,0.8436,0.8224,0.798,0.7694,0.7352,0.693,0.6382,0.5607,0.4289,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9997,0.9994,0.9989,0.9983,0.9975,0.9964,0.995,0.9933,0.9912,0.9886,0.9856,0.9821,0.9781,0.9735,0.9682,0.9622,0.9556,0.9481,0.9397,0.9304,0.9201,0.9086,0.8957,0.8814,0.8653,0.8471,0.8263,0.8025,0.7745,0.7411,0.6998,0.6462,0.5704,0.4412,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9997,0.9994,0.999,0.9984,0.9976,0.9965,0.9951,0.9934,0.9914,0.9889,0.986,0.9825,0.9786,0.974,0.9689,0.9631,0.9565,0.9492,0.941,0.9319,0.9218,0.9106,0.898,0.884,0.8682,0.8504,0.8301,0.8068,0.7794,0.7467,0.7063,0.6539,0.5796,0.453,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9997,0.9994,0.999,0.9984,0.9976,0.9966,0.9952,0.9936,0.9916,0.9891,0.9863,0.9829,0.979,0.9746,0.9695,0.9639,0.9575,0.9503,0.9423,0.9334,0.9235,0.9125,0.9002,0.8864,0.871,0.8536,0.8337,0.8109,0.7841,0.7521,0.7125,0.6612,0.5885,0.4643,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9997,0.9994,0.999,0.9984,0.9977,0.9966,0.9953,0.9937,0.9917,0.9894,0.9865,0.9833,0.9795,0.9751,0.9702,0.9646,0.9583,0.9513,0.9435,0.9348,0.9251,0.9143,0.9023,0.8888,0.8737,0.8566,0.8372,0.8148,0.7886,0.7572,0.7185,0.6682,0.597,0.4753,0.0],[1.0,1.0,1.0,1.0,0.9999,0.9998,0.9997,0.9994,0.999,0.9985,0.9977,0.9967,0.9954,0.9938,0.9919,0.9896,0.9868,0.9836,0.9799,0.9756,0.9708,0.9653,0.9592,0.9523,0.9447,0.9361,0.9266,0.916,0.9042,0.8911,0.8763,0.8596,0.8405,0.8186,0.7929,0.7622,0.7243,0.675,0.6052,0.4858,0.0]]}, K = {"YB":82.0,"DV":128.0,"KX":0.38,"KY":0.32,"U0":26.0,"U1":600.0,"UC":313.0,"VC":64.0,"DPURE":168.0,"R4":72.0,"Z1":56.0};
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var LANG = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase(), LOC = ({"tr":{"CH":[{"t":"Bağlaşım{EQ}Eğrilik","rail":"Bağlaşım","sub":"Düzlemsel Limit · <i>g</i><sub>s</sub> = <i>λ</i> / 4π<i>N</i> → 0","beats":[["Zayıf Bağlaşım","<i>λ</i> ≪ 1 için ayar teorisi Feynman diyagramlarıyla hesaplanır. Hacimde sicim, eğrilik yarıçapı kadar büyüktür, <i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup> &gt; 1: hiçbir geometriye güvenilemez."],["Hiçbir Taraf Basit Değil","<i>λ</i> ∼ 1 civarında iki açılım da geçerliliğini yitirir. Buradaki kesin sonuçlar her bağlaşımda geçerli yöntemlerden gelir: süpersimetrik lokalizasyon ve integrabilite."],["Klasik Kütleçekim","<i>λ</i> ≫ 1 için sicim eğrilik yarıçapından çok daha küçüktür ve noktasal bir parçacık gibi hareket eder: AdS<sub>5</sub> × S<sup>5</sup> üzerindeki klasik süperkütleçekim, güçlü bağlaşımlı ayar teorisini hesaplar; düzeltmeler <i>λ</i><sup>−1/2</sup>’nin kuvvetleri biçimindedir."]],"tag":["Sicim Uzunluğu","<i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup>","Bir AdS Yarıçapına Göre Ölçekli Çizildi"],"nums":["<i>λ</i>","<i>R</i> / <i>ℓ</i><sub>s</sub>","<i>α</i>′ / <i>R</i>²"]},{"t":"Enerji{EQ}Derinlik","rail":"Derinlik","sub":"Saf AdS<sub>5</sub> · <i>ds</i>² = <i>R</i>²(<i>dz</i>² + <i>dx</i>²) / <i>z</i>²","beats":[["Morötesi","Sınırın yakınında bükülme çarpanı <i>R</i>/<i>z</i> büyüktür: öz boyutu sabit bir hacim nesnesi, ayar teorisinin küçük ve yüksek enerjili bir uyarılmasıdır."],["Aynı Top, Daha Büyük Görüntü","Top öz yarıçapını, 0,6 <i>R</i>, korur ve her derinlikte döşemenin aynı birkaç hücresini kaplar. Sınırdaki görüntüsü <i>z</i> ile büyür, enerjisi 1/<i>z</i> ile düşer."],["Kızılötesi","Hacmin derinlerinde uzun mesafeler ve düşük enerjiler yatar. Radyal yön, ayar teorisinin enerji ölçeğidir: içeri doğru ilerlemek, morötesinden kızılötesine akmaktır."]],"tag":["Enerji Ölçeği","<i>μ</i> ∝ 1 / <i>z</i>","Döşemenin Her Hücresi Aynı Öz Boyuttadır"],"nums":["<i>z</i> / <i>z</i><sub>0</sub>","<i>μ</i> / <i>μ</i><sub>0</sub>","Görüntü / <i>z</i><sub>0</sub>"]},{"t":"Operatör{EQ}Alan","rail":"Alanlar","sub":"Skaler Alan · <i>K</i><sub><i>Δ</i></sub> ∝ (<i>z</i> / (<i>z</i>² + <i>x</i>²))<sup><i>Δ</i></sup>","beats":[["Alternatif Kuantumlama","−4 ≤ <i>m</i>²<i>R</i>² &lt; −3 için alanın sınır yakınındaki iki düşüşü de normalize edilebilirdir ve ikisinden biri kaynak rolünü üstlenebilir: unitarite sınırı <i>Δ</i> = 1’e kadar 1 ≤ <i>Δ</i> &lt; 2 boyutlarına izin verilir."],["BF Sınırının Üstünde","AdS’de negatif bir kütle karesi, Breitenlohner–Freedman sınırına, <i>m</i>²<i>R</i>² = −4, kadar kararlıdır. Kiral birincil operatörler Tr&#8201;<i>X</i><sup><i>k</i></sup> için <i>Δ</i> = <i>k</i>’dir; en hafifi, <i>Δ</i> = 2, tam olarak sınırın üzerindedir."],["Marjinal Ve İlgisiz","<i>Δ</i> = 4’te alan kütlesizdir; Tr&#8201;<i>F</i>² ile eşleşen dilaton gibi. <i>Δ</i> büyüdükçe alan kaynağına daha sıkı sarılır ve korelasyonlar 1/|<i>x</i>|<sup>2<i>Δ</i></sup> gibi düşer."]],"tag":["Kütle ⟷ Boyut","<i>m</i>²<i>R</i>² = <i>Δ</i>(<i>Δ</i> − 4)","Sınır-Hacim Yayıcısının Eş-Değer Küreleri"],"nums":["<i>Δ</i>","<i>m</i>²<i>R</i>²","<i>ν</i> = |<i>Δ</i> − 2|"]},{"t":"Wilson Döngüsü{EQ}Sicim","rail":"Wilson Döngüleri","sub":"Dairesel Döngü · Her <i>λ</i>’da Kesin, <i>N</i> → ∞","beats":[["Gökkuşağı Diyagramları","Zayıf bağlaşımda döngü, uçları üzerinde biten gluon ve skaler yayıcılarla giydirilir. Daire için yalnızca düzlemsel gökkuşağı diyagramları katkı verir: ⟨<i>W</i>⟩ = 1 + <i>λ</i>/8 + <i>λ</i>²/192 + …"],["Her Mertebeye Toplanmış","Gökkuşakları, kesin çözülen Gauss tipi bir matris modeli oluşturur: ⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>. Terimleri ortalamada ⟨<i>n</i>⟩ yayıcı taşır, büyük <i>λ</i>’da yaklaşık √<i>λ</i>/2: giderek daha çok kirişli diyagramlar diski doldurur."],["Sicim Dünya-Yaprağı","Güçlü bağlaşımda döngü bir sicim dünya-yaprağını sınırlar: <i>x</i>² + <i>z</i>² = <i>a</i>² yarımküresi. Düzenlileştirilmiş alanı ⟨<i>W</i>⟩ ≈ e<sup>√<i>λ</i></sup> verir; bu, kesin sonucun büyük-<i>λ</i> limitidir."]],"tag":["Dairesel Döngü","⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>","Kirişler: ⟨<i>n</i>⟩, Ortalama Yayıcı Sayısı"],"nums":["<i>λ</i>","ln⟨<i>W</i>⟩","⟨<i>n</i>⟩"]},{"t":"Sıcaklık{EQ}Ufuk","rail":"Sıcaklık","sub":"Düzlemsel Kara Bran · <i>f</i>(<i>z</i>) = 1 − <i>z</i>⁴ / <i>z</i><sub>h</sub>⁴","beats":[["Hawking Sıcaklığı","Sonlu sıcaklıkta hacim düzlemsel bir ufukta biter ve ufkun Hawking sıcaklığı ayar teorisinin sıcaklığıdır: <i>T</i> = 1/π<i>z</i><sub>h</sub>. Plazma ne kadar sıcaksa ufuk sınıra o kadar yaklaşır."],["Entropi Alandır","Entropi yoğunluğu, sınır hacmi başına ufuk alanının 4<i>G</i><sub>5</sub>’e bölümüdür: (<i>R</i>/<i>z</i><sub>h</sub>)³ / 4<i>G</i><sub>5</sub> = (π²/2)<i>N</i>²<i>T</i>³. Tabandaki hücrelerin öz boyutu sabittir; ufuk yükseldikçe daha çoğu sığar."],["Dörtte Üç","Aynı alanlardan oluşan serbest bir gazın entropisi (2π²/3)<i>N</i>²<i>T</i>³’tür: güçlü bağlaşımlı plazma bunun ¾’ünü taşır. Kayma viskozitesi <i>η</i>/<i>s</i> = 1/4π’dir, neredeyse mükemmel bir akışkanınki."]],"tag":["Kara Bran","<i>T</i> = 1 / π<i>z</i><sub>h</sub>","<i>s</i> = (π²/2)<i>N</i>²<i>T</i>³ · <i>η</i> / <i>s</i> = 1/4π"],"nums":["<i>T</i> / <i>T</i><sub>0</sub>","<i>z</i><sub>h</sub> / <i>z</i><sub>h,0</sub>","<i>s</i> / <i>N</i>²<i>T</i><sub>0</sub>³"]},{"t":"Dolanıklık{EQ}Alan","rail":"Dolanıklık","sub":"<i>ℓ</i> Genişliğinde Şerit · <i>T</i> Sıcaklığında Kara Bran","beats":[["Küçük Bölge","Dar bir şerit kısa mesafeleri yoklar: minimal yüzeyi, geometrinin saf AdS<sub>5</sub> olduğu sınır yakınında kalır. Sıcaklık yalnızca Δ<i>S</i> ∝ <i>ℓ</i>² ekler: dolanıklığın birinci yasası."],["Ufka Ulaşmak","Şerit genişledikçe yüzey daha derine iner, <i>z</i><sub>*</sub> → <i>z</i><sub>h</sub>. Ufku asla geçmez: durağan bir kara branda minimal yüzeyler dışarıda kalır."],["Hacim Yasası","Geniş bir yüzey ufuk boyunca uzanır ve alanı genişlikle büyür: <i>S</i><sub><i>A</i></sub>’nın sıcaklıkla gelen kısmı termal entropiye, <i>s</i>&#8201;Vol(<i>A</i>), yaklaşır."]],"tag":["Ryu–Takayanagi","<i>S</i><sub><i>A</i></sub> = Area(<i>γ</i><sub><i>A</i></sub>) / 4<i>G</i><sub>N</sub>","AdS<sub>5</sub> Kara Branında Kesin Minimal Yüzey"],"nums":["<i>ℓT</i>","<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>","Δ<i>S</i> / <i>s</i>&#8201;Vol"]}],"TIP":[[["<i>ℓ</i><sub>s</sub> / <i>R</i>"],["<i>R</i> / <i>ℓ</i><sub>s</sub>"]],[["<i>μ</i> / <i>μ</i><sub>0</sub>"],["Görüntü / <i>z</i><sub>0</sub>"]],[["<i>m</i>²<i>R</i>²"],["<i>ν</i>"]],[["Kesin"],["Zayıf · <i>λ</i>/8"],["Güçlü"]],[["Ufuk"],["Serbest Gaz"],["Oran"]],[["Δ<i>S</i> / <i>s</i>&#8201;Vol"],["<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>"]]],"STEPF":"Adım {i} / {n}","TXT":{"playing":"Oynuyor","paused":"Durdu","pause":"Gezgini duraklat","play":"Gezgini oynat"},"DEC":",","SVG":{"BOUNDARY ·":"SINIR ·","BULK · STRINGS AND GRAVITY":"HACİM · SİCİMLER VE KÜTLEÇEKİM","HORIZON ·":"UFUK ·",") SYM · 3+1D":") SYM · 3+1D","AdS":"AdS","No Closed Form":"Kapalı Formül Yok","Weak Coupling":"Zayıf Bağlaşım","Strong Coupling":"Güçlü Bağlaşım"}},"de":{"CH":[{"t":"Kopplung{EQ}Krümmung","rail":"Kopplung","sub":"Planarer Limes · <i>g</i><sub>s</sub> = <i>λ</i> / 4π<i>N</i> → 0","beats":[["Schwache Kopplung","Für <i>λ</i> ≪ 1 wird die Eichtheorie mit Feynman-Diagrammen berechnet. Im Bulk ist der String so groß wie der Krümmungsradius, <i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup> &gt; 1: Keiner Geometrie ist zu trauen."],["Keine Seite Ist Einfach","Um <i>λ</i> ∼ 1 versagen beide Entwicklungen. Exakte Ergebnisse kommen hier aus Methoden, die bei jeder Kopplung gelten: supersymmetrische Lokalisierung und Integrabilität."],["Klassische Gravitation","Für <i>λ</i> ≫ 1 ist der String viel kleiner als der Krümmungsradius und bewegt sich wie ein Punktteilchen: Klassische Supergravitation auf AdS<sub>5</sub> × S<sup>5</sup> berechnet die stark gekoppelte Eichtheorie, mit Korrekturen in Potenzen von <i>λ</i><sup>−1/2</sup>."]],"tag":["Stringlänge","<i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup>","Maßstabsgetreu Zu Einem AdS-Radius"],"nums":["<i>λ</i>","<i>R</i> / <i>ℓ</i><sub>s</sub>","<i>α</i>′ / <i>R</i>²"]},{"t":"Energie{EQ}Tiefe","rail":"Tiefe","sub":"Reines AdS<sub>5</sub> · <i>ds</i>² = <i>R</i>²(<i>dz</i>² + <i>dx</i>²) / <i>z</i>²","beats":[["Ultraviolett","Nahe am Rand ist der Warp-Faktor <i>R</i>/<i>z</i> groß: Ein Bulk-Objekt fester Eigengröße ist eine kleine, hochenergetische Anregung der Eichtheorie."],["Dieselbe Kugel, Größeres Bild","Die Kugel behält ihren Eigenradius, 0,6 <i>R</i>, und bedeckt in jeder Tiefe dieselben wenigen Zellen der Pflasterung. Ihr Bild auf dem Rand wächst wie <i>z</i>, ihre Energie fällt wie 1/<i>z</i>."],["Infrarot","Tief im Bulk liegen große Abstände und niedrige Energien. Die radiale Richtung ist die Energieskala der Eichtheorie: Der Weg nach innen führt vom Ultravioletten ins Infrarote."]],"tag":["Energieskala","<i>μ</i> ∝ 1 / <i>z</i>","Jede Zelle Der Pflasterung Hat Dieselbe Eigengröße"],"nums":["<i>z</i> / <i>z</i><sub>0</sub>","<i>μ</i> / <i>μ</i><sub>0</sub>","Bild / <i>z</i><sub>0</sub>"]},{"t":"Operator{EQ}Feld","rail":"Felder","sub":"Skalarfeld · <i>K</i><sub><i>Δ</i></sub> ∝ (<i>z</i> / (<i>z</i>² + <i>x</i>²))<sup><i>Δ</i></sup>","beats":[["Alternative Quantisierung","Für −4 ≤ <i>m</i>²<i>R</i>² &lt; −3 sind beide Randabfälle des Feldes normierbar, und jeder kann als Quelle dienen: Dimensionen 1 ≤ <i>Δ</i> &lt; 2 sind erlaubt, bis hinab zur Unitaritätsschranke <i>Δ</i> = 1."],["Über Der BF-Schranke","In AdS ist ein negatives Massenquadrat bis zur Breitenlohner-Freedman-Schranke stabil, <i>m</i>²<i>R</i>² = −4. Die chiralen Primäroperatoren Tr&#8201;<i>X</i><sup><i>k</i></sup> haben <i>Δ</i> = <i>k</i>; der leichteste, <i>Δ</i> = 2, liegt genau auf der Schranke."],["Marginal Und Irrelevant","Bei <i>Δ</i> = 4 ist das Feld masselos, wie das Dilaton, das zu Tr&#8201;<i>F</i>² gehört. Je größer <i>Δ</i>, desto enger schmiegt sich das Feld an seine Quelle, und Korrelationen fallen wie 1/|<i>x</i>|<sup>2<i>Δ</i></sup> ab."]],"tag":["Masse ⟷ Dimension","<i>m</i>²<i>R</i>² = <i>Δ</i>(<i>Δ</i> − 4)","Niveauflächen Des Bulk-Rand-Propagators"],"nums":["<i>Δ</i>","<i>m</i>²<i>R</i>²","<i>ν</i> = |<i>Δ</i> − 2|"]},{"t":"Wilson-Schleife{EQ}String","rail":"Wilson-Schleifen","sub":"Kreisförmige Schleife · Exakt Für Jedes <i>λ</i>, <i>N</i> → ∞","beats":[["Regenbogendiagramme","Bei schwacher Kopplung wird die Schleife von Gluon- und Skalarpropagatoren bekleidet, die auf ihr enden. Für den Kreis tragen nur die planaren Regenbogendiagramme bei: ⟨<i>W</i>⟩ = 1 + <i>λ</i>/8 + <i>λ</i>²/192 + …"],["Zu Allen Ordnungen Summiert","Die Regenbögen bilden ein Gaußsches Matrixmodell, das exakt gelöst ist: ⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>. Im Mittel tragen seine Terme ⟨<i>n</i>⟩ Propagatoren, etwa √<i>λ</i>/2 bei großem <i>λ</i>: Diagramme mit immer mehr Sehnen füllen die Scheibe."],["Die String-Weltfläche","Bei starker Kopplung berandet die Schleife eine String-Weltfläche, die Halbkugel <i>x</i>² + <i>z</i>² = <i>a</i>². Ihre regularisierte Fläche ergibt ⟨<i>W</i>⟩ ≈ e<sup>√<i>λ</i></sup>, den Grenzwert des exakten Ergebnisses für großes <i>λ</i>."]],"tag":["Kreisförmige Schleife","⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>","Sehnen: ⟨<i>n</i>⟩, Die Mittlere Zahl Der Propagatoren"],"nums":["<i>λ</i>","ln⟨<i>W</i>⟩","⟨<i>n</i>⟩"]},{"t":"Temperatur{EQ}Horizont","rail":"Temperatur","sub":"Planare Schwarze Brane · <i>f</i>(<i>z</i>) = 1 − <i>z</i>⁴ / <i>z</i><sub>h</sub>⁴","beats":[["Hawking-Temperatur","Bei endlicher Temperatur endet der Bulk an einem planaren Horizont, und dessen Hawking-Temperatur ist die Temperatur der Eichtheorie: <i>T</i> = 1/π<i>z</i><sub>h</sub>. Je heißer das Plasma, desto näher rückt der Horizont an den Rand."],["Entropie Ist Fläche","Die Entropiedichte ist die Horizontfläche pro Randvolumen geteilt durch 4<i>G</i><sub>5</sub>: (<i>R</i>/<i>z</i><sub>h</sub>)³ / 4<i>G</i><sub>5</sub> = (π²/2)<i>N</i>²<i>T</i>³. Die Zellen auf dem Boden haben eine feste Eigengröße; je höher der Horizont steigt, desto mehr passen hinein."],["Drei Viertel","Ein freies Gas derselben Felder hat (2π²/3)<i>N</i>²<i>T</i>³: Das stark gekoppelte Plasma trägt ¾ davon. Seine Scherviskosität ist <i>η</i>/<i>s</i> = 1/4π, die einer nahezu perfekten Flüssigkeit."]],"tag":["Schwarze Brane","<i>T</i> = 1 / π<i>z</i><sub>h</sub>","<i>s</i> = (π²/2)<i>N</i>²<i>T</i>³ · <i>η</i> / <i>s</i> = 1/4π"],"nums":["<i>T</i> / <i>T</i><sub>0</sub>","<i>z</i><sub>h</sub> / <i>z</i><sub>h,0</sub>","<i>s</i> / <i>N</i>²<i>T</i><sub>0</sub>³"]},{"t":"Verschränkung{EQ}Fläche","rail":"Verschränkung","sub":"Streifen Der Breite <i>ℓ</i> · Schwarze Brane Bei Temperatur <i>T</i>","beats":[["Kleiner Bereich","Ein schmaler Streifen tastet kurze Abstände ab: Seine Minimalfläche bleibt nahe am Rand, wo die Geometrie reines AdS<sub>5</sub> ist. Die Temperatur fügt nur Δ<i>S</i> ∝ <i>ℓ</i>² hinzu, das erste Gesetz der Verschränkung."],["Den Horizont Erreichen","Wird der Streifen breiter, reicht die Fläche tiefer, <i>z</i><sub>*</sub> → <i>z</i><sub>h</sub>. Sie überquert den Horizont nie: In einer statischen schwarzen Brane bleiben Minimalflächen außerhalb."],["Volumengesetz","Eine breite Fläche verläuft entlang des Horizonts, und ihr Inhalt wächst mit der Breite: Der durch die Temperatur hinzukommende Teil von <i>S</i><sub><i>A</i></sub> nähert sich der thermischen Entropie <i>s</i>&#8201;Vol(<i>A</i>)."]],"tag":["Ryu–Takayanagi","<i>S</i><sub><i>A</i></sub> = Area(<i>γ</i><sub><i>A</i></sub>) / 4<i>G</i><sub>N</sub>","Exakte Minimalfläche In Der Schwarzen AdS<sub>5</sub>-Brane"],"nums":["<i>ℓT</i>","<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>","Δ<i>S</i> / <i>s</i>&#8201;Vol"]}],"TIP":[[["<i>ℓ</i><sub>s</sub> / <i>R</i>"],["<i>R</i> / <i>ℓ</i><sub>s</sub>"]],[["<i>μ</i> / <i>μ</i><sub>0</sub>"],["Bild / <i>z</i><sub>0</sub>"]],[["<i>m</i>²<i>R</i>²"],["<i>ν</i>"]],[["Exakt"],["Schwach · <i>λ</i>/8"],["Stark"]],[["Horizont"],["Freies Gas"],["Verhältnis"]],[["Δ<i>S</i> / <i>s</i>&#8201;Vol"],["<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>"]]],"STEPF":"Schritt {i} Von {n}","TXT":{"playing":"Läuft","paused":"Pausiert","pause":"Explorer anhalten","play":"Explorer abspielen"},"DEC":",","SVG":{"BOUNDARY ·":"RAND ·","BULK · STRINGS AND GRAVITY":"BULK · STRINGS UND GRAVITATION","HORIZON ·":"HORIZONT ·",") SYM · 3+1D":") SYM · 3+1D","AdS":"AdS","No Closed Form":"Keine Geschlossene Form","Weak Coupling":"Schwache Kopplung","Strong Coupling":"Starke Kopplung"}}})[LANG] || null;
  var q = function (s) { return ov.querySelector(s); }, qa = function (s) { return [].slice.call(ov.querySelectorAll(s)); };
  var R = function (el) { return el.getBoundingClientRect(); };

  /* ---------- card header: title, subtitle and the Details button on one line where they fit ---------- */
  var hd = card.querySelector('.diagram-header'), hdW = -1;
  var fitHead = function (force) {
    if (!hd) return;
    var w = hd.clientWidth; if (!force && w === hdW) return; hdW = w;
    hd.classList.remove('is-stack'); hd.classList.add('is-row');
    if (hd.scrollWidth > hd.clientWidth + 0.5) { hd.classList.remove('is-row'); hd.classList.add('is-stack'); }
  };
  fitHead(true);
  if ('ResizeObserver' in window) new ResizeObserver(function () { requestAnimationFrame(function () { fitHead(false); }); }).observe(hd || card);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { fitHead(true); });

  /* ---------- texts (one place, for translation) ---------- */
  var EQ = '<span class="f2d-ar">⟷</span>';
  var CH = [
    { t: 'Coupling' + EQ + 'Curvature', rail: 'Coupling', x: '<i>λ</i>',
      sub: 'Planar Limit · <i>g</i><sub>s</sub> = <i>λ</i> / 4π<i>N</i> → 0',
      beats: [
        { at: 0, t: 'Weak Coupling', say: 'For <i>λ</i> ≪ 1 the gauge theory is computed with Feynman diagrams. In the bulk the string is as large as the curvature radius, <i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup> &gt; 1: no geometry can be trusted.' },
        { at: 1, t: 'Neither Side Is Simple', say: 'Around <i>λ</i> ∼ 1 both expansions fail. Exact results here come from methods that hold at every coupling: supersymmetric localization and integrability.' },
        { at: 30, t: 'Classical Gravity', say: 'For <i>λ</i> ≫ 1 the string is far smaller than the curvature radius and moves like a point particle: classical supergravity on AdS<sub>5</sub> × S<sup>5</sup> computes the strongly coupled gauge theory, with corrections in powers of <i>λ</i><sup>−1/2</sup>.' }],
      tag: ['String Length', '<i>ℓ</i><sub>s</sub> / <i>R</i> = <i>λ</i><sup>−1/4</sup>', 'Drawn To Scale Against One AdS Radius'],
      nums: [['<i>λ</i>', ''], ['<i>R</i> / <i>ℓ</i><sub>s</sub>', ''], ['<i>α</i>′ / <i>R</i>²', '']] },
    { t: 'Energy' + EQ + 'Depth', rail: 'Depth', x: '<i>z</i> / <i>z</i><sub>0</sub>',
      sub: 'Pure AdS<sub>5</sub> · <i>ds</i>² = <i>R</i>²(<i>dz</i>² + <i>dx</i>²) / <i>z</i>²',
      beats: [
        { at: 0, t: 'Ultraviolet', say: 'Near the boundary the warp factor <i>R</i>/<i>z</i> is large: a bulk object of fixed proper size is a small, high-energy excitation of the gauge theory.' },
        { at: 0.9, t: 'Same Ball, Larger Image', say: 'The ball keeps its proper radius, 0.6 <i>R</i>, and covers the same few cells of the tiling at every depth. Its image on the boundary grows like <i>z</i>, its energy falls like 1/<i>z</i>.' },
        { at: 1.9, t: 'Infrared', say: 'Deep in the bulk lie long distances and low energies. The radial direction is the energy scale of the gauge theory: moving inward runs from the ultraviolet to the infrared.' }],
      tag: ['Energy Scale', '<i>μ</i> ∝ 1 / <i>z</i>', 'Every Cell Of The Tiling Has The Same Proper Size'],
      nums: [['<i>z</i> / <i>z</i><sub>0</sub>', ''], ['<i>μ</i> / <i>μ</i><sub>0</sub>', ''], ['Image / <i>z</i><sub>0</sub>', '']] },
    { t: 'Operator' + EQ + 'Field', rail: 'Fields', x: '<i>Δ</i>',
      sub: 'Scalar Field · <i>K</i><sub><i>Δ</i></sub> ∝ (<i>z</i> / (<i>z</i>² + <i>x</i>²))<sup><i>Δ</i></sup>',
      beats: [
        { at: 0, t: 'Alternative Quantization', say: 'For −4 ≤ <i>m</i>²<i>R</i>² &lt; −3 both falloffs of the field near the boundary are normalizable, and either one can act as the source: dimensions 1 ≤ <i>Δ</i> &lt; 2 are allowed, down to the unitarity bound <i>Δ</i> = 1.' },
        { at: 2, t: 'Above The BF Bound', say: 'In AdS a negative mass squared is stable down to the Breitenlohner–Freedman bound, <i>m</i>²<i>R</i>² = −4. The chiral primaries Tr&#8201;<i>X</i><sup><i>k</i></sup> have <i>Δ</i> = <i>k</i>; the lightest, <i>Δ</i> = 2, sits exactly on the bound.' },
        { at: 4, t: 'Marginal And Irrelevant', say: 'At <i>Δ</i> = 4 the field is massless, like the dilaton paired with Tr&#8201;<i>F</i>². The larger <i>Δ</i>, the more tightly the field hugs its source, and correlations fall off as 1/|<i>x</i>|<sup>2<i>Δ</i></sup>.' }],
      tag: ['Mass ⟷ Dimension', '<i>m</i>²<i>R</i>² = <i>Δ</i>(<i>Δ</i> − 4)', 'Level Spheres Of The Bulk-To-Boundary Propagator'],
      nums: [['<i>Δ</i>', ''], ['<i>m</i>²<i>R</i>²', ''], ['<i>ν</i> = |<i>Δ</i> − 2|', '']] },
    { t: 'Wilson Loop' + EQ + 'String', rail: 'Wilson Loops', x: '<i>λ</i>',
      sub: 'Circular Loop · Exact At Every <i>λ</i>, <i>N</i> → ∞',
      beats: [
        { at: 0, t: 'Rainbow Diagrams', say: 'At weak coupling the loop is dressed by gluon and scalar propagators that end on it. For the circle only the planar rainbow diagrams contribute: ⟨<i>W</i>⟩ = 1 + <i>λ</i>/8 + <i>λ</i>²/192 + …' },
        { at: 1, t: 'Summed To All Orders', say: 'The rainbows form a Gaussian matrix model, solved exactly: ⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>. On average its terms carry ⟨<i>n</i>⟩ propagators, about √<i>λ</i>/2 at large <i>λ</i>: diagrams with ever more chords fill the disc.' },
        { at: 30, t: 'The String Worldsheet', say: 'At strong coupling the loop bounds a string worldsheet, the hemisphere <i>x</i>² + <i>z</i>² = <i>a</i>². Its regularized area gives ⟨<i>W</i>⟩ ≈ e<sup>√<i>λ</i></sup>, the large-<i>λ</i> limit of the exact result.' }],
      tag: ['Circular Loop', '⟨<i>W</i>⟩ = 2<i>I</i><sub>1</sub>(√<i>λ</i>) / √<i>λ</i>', 'Chords: ⟨<i>n</i>⟩, The Mean Number Of Propagators'],
      nums: [['<i>λ</i>', ''], ['ln⟨<i>W</i>⟩', ''], ['⟨<i>n</i>⟩', '']] },
    { t: 'Temperature' + EQ + 'Horizon', rail: 'Temperature', x: '<i>T</i> / <i>T</i><sub>0</sub>',
      sub: 'Planar Black Brane · <i>f</i>(<i>z</i>) = 1 − <i>z</i>⁴ / <i>z</i><sub>h</sub>⁴',
      beats: [
        { at: 0, t: 'Hawking Temperature', say: 'At finite temperature the bulk ends on a planar horizon, and its Hawking temperature is the temperature of the gauge theory: <i>T</i> = 1/π<i>z</i><sub>h</sub>. The hotter the plasma, the closer the horizon comes to the boundary.' },
        { at: 1.4, t: 'Entropy Is Area', say: 'The entropy density is the horizon area per boundary volume over 4<i>G</i><sub>5</sub>: (<i>R</i>/<i>z</i><sub>h</sub>)³ / 4<i>G</i><sub>5</sub> = (π²/2)<i>N</i>²<i>T</i>³. The cells on the floor have a fixed proper size; as the horizon rises, more of them fit.' },
        { at: 2.2, t: 'Three Quarters', say: 'A free gas of the same fields has (2π²/3)<i>N</i>²<i>T</i>³: the strongly coupled plasma carries ¾ of it. Its shear viscosity is <i>η</i>/<i>s</i> = 1/4π, that of a nearly perfect fluid.' }],
      tag: ['Black Brane', '<i>T</i> = 1 / π<i>z</i><sub>h</sub>', '<i>s</i> = (π²/2)<i>N</i>²<i>T</i>³ · <i>η</i> / <i>s</i> = 1/4π'],
      nums: [['<i>T</i> / <i>T</i><sub>0</sub>', ''], ['<i>z</i><sub>h</sub> / <i>z</i><sub>h,0</sub>', ''], ['<i>s</i> / <i>N</i>²<i>T</i><sub>0</sub>³', '']] },
    { t: 'Entanglement' + EQ + 'Area', rail: 'Entanglement', x: '<i>ℓT</i>',
      sub: 'Strip Of Width <i>ℓ</i> · Black Brane At Temperature <i>T</i>',
      beats: [
        { at: 0, t: 'Small Region', say: 'A narrow strip probes short distances: its minimal surface stays near the boundary, where the geometry is pure AdS<sub>5</sub>. The temperature adds only Δ<i>S</i> ∝ <i>ℓ</i>², the first law of entanglement.' },
        { at: 0.15, t: 'Reaching The Horizon', say: 'As the strip widens, the surface reaches deeper, <i>z</i><sub>*</sub> → <i>z</i><sub>h</sub>. It never crosses the horizon: in a static black brane, minimal surfaces stay outside.' },
        { at: 0.6, t: 'Volume Law', say: 'A wide surface runs along the horizon and its area grows with the width: the part of <i>S</i><sub><i>A</i></sub> added by the temperature approaches the thermal entropy <i>s</i>&#8201;Vol(<i>A</i>).' }],
      tag: ['Ryu–Takayanagi', '<i>S</i><sub><i>A</i></sub> = Area(<i>γ</i><sub><i>A</i></sub>) / 4<i>G</i><sub>N</sub>', 'Exact Minimal Surface In The AdS<sub>5</sub> Black Brane'],
      nums: [['<i>ℓT</i>', ''], ['<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>', ''], ['Δ<i>S</i> / <i>s</i>&#8201;Vol', '']] }
  ];
  var TIP = [
    [['<i>ℓ</i><sub>s</sub> / <i>R</i>'], ['<i>R</i> / <i>ℓ</i><sub>s</sub>']],
    [['<i>μ</i> / <i>μ</i><sub>0</sub>'], ['Image / <i>z</i><sub>0</sub>']],
    [['<i>m</i>²<i>R</i>²'], ['<i>ν</i>']],
    [['Exact'], ['Weak · <i>λ</i>/8'], ['Strong']],
    [['Horizon'], ['Free Gas'], ['Ratio']],
    [['Δ<i>S</i> / <i>s</i>&#8201;Vol'], ['<i>z</i><sub>*</sub> / <i>z</i><sub>h</sub>']]
  ];
  var STEPF = 'Step {i} Of {n}';
  var TXT = { playing: 'Playing', paused: 'Paused', pause: 'Pause the explorer', play: 'Play the explorer' };
  var DEC = '.';
  if (LOC) {
    CH.forEach(function (c, i) { var L = LOC.CH[i]; c.t = L.t.replace('{EQ}', EQ); c.rail = L.rail; c.sub = L.sub; c.tag = L.tag;
      c.beats.forEach(function (b, j) { b.t = L.beats[j][0]; b.say = L.beats[j][1]; }); c.nums.forEach(function (n, j) { n[0] = L.nums[j]; }); });
    TIP = LOC.TIP; STEPF = LOC.STEPF; for (var tk in LOC.TXT) TXT[tk] = LOC.TXT[tk]; DEC = LOC.DEC || '.';
    // lettering inside the graphics (the page translation does not reach into SVG): each piece of text between the
    // italic symbols is translated on its own, so that the symbols keep their style; decimals take the sign of the page
    [card, ov].forEach(function (root) {
      [].forEach.call(root.querySelectorAll('svg text, svg tspan'), function (el) {
        [].forEach.call(el.childNodes, function (n) {
          if (n.nodeType !== 3) return;
          var k = n.nodeValue.trim();
          if (LOC.SVG && LOC.SVG[k]) n.nodeValue = n.nodeValue.replace(k, LOC.SVG[k]);
          if (DEC !== '.' && /\d\.\d/.test(n.nodeValue)) n.nodeValue = n.nodeValue.replace(/(\d)\.(\d)/g, '$1' + DEC + '$2');
        });
      });
    });
    // numbers that stand alone in the markup (axis ticks, plot limits) take the same decimal sign; everything that contains
    // a word is translated with the page
    if (DEC !== '.') [card, ov].forEach(function (root) {
      var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n, list = [];
      while ((n = w.nextNode())) {
        var pe = n.parentNode;
        if (/\d\.\d/.test(n.nodeValue) && !/[A-Za-z\u00C0-\u024F]/.test(n.nodeValue) && !(pe.closest && pe.closest('svg, script, style, [data-v]'))) list.push(n);
      }
      list.forEach(function (n) { n.nodeValue = n.nodeValue.replace(/(\d)\.(\d)/g, '$1' + DEC + '$2'); });
    });
  }
  var nf = function (x, n) { var v = x.toFixed(n); return DEC === '.' ? v : v.replace('.', DEC); };
  var fl = function (l) { return l < 10 ? nf(l, 2) : l < 100 ? nf(l, 1) : nf(l, 0); };
  CH.forEach(function (c) { c.beats.forEach(function (b, j) { b.i = j + 1; b.n = c.beats.length; b.say = b.say.replace(/(<\/i>|<\/sub>|<\/sup>) = /g, '$1\u00a0=\u00a0').replace(/ %/g, '\u202f%'); }); });

  /* ---------- physics: the six plotted functions ---------- */
  var I1 = function (x) { var s = 0, t = x / 2, k = 0; while (true) { s += t; k++; t *= (x / 2) * (x / 2) / (k * (k + 1)); if (t < 1e-16 * s) return s; } };
  var lnW = function (l) { var x = Math.sqrt(l); return x === 0 ? 0 : Math.log(2 * I1(x) / x); };
  var I0 = function (x) { var s = 0, t = 1, k = 0; while (true) { s += t; k++; t *= (x / 2) * (x / 2) / (k * k); if (t < 1e-16 * s) return s; } };
  // mean number of propagators in the rainbow sum: <n> = lambda d ln<W>/d lambda = sqrt(l) I0 / (2 I1) - 1
  var nmean = function (l) { var x = Math.sqrt(l); return x < 1e-6 ? l / 8 : x * I0(x) / (2 * I1(x)) - 1; };
  var rtRow = function (lt) {         // interpolation in the table of exact strip surfaces (equal steps in lT)
    var L = RT.lt, a = (lt - L[0]) / (L[L.length - 1] - L[0]) * (L.length - 1);
    var i = Math.max(0, Math.min(L.length - 2, Math.floor(a))), w = Math.min(1, Math.max(0, a - i));
    return { i: i, w: w, q: RT.q[i] * (1 - w) + RT.q[i + 1] * w, r: RT.r[i] * (1 - w) + RT.r[i + 1] * w };
  };
  var FN = [
    function (l) { return Math.pow(l, -0.25); },
    function (z) { return 1 / z; },
    function (d) { return d * (d - 4); },
    lnW,
    function (t) { return Math.PI * Math.PI / 2 * t * t * t; },
    function (lt) { return rtRow(lt).r; }
  ];
  var Xs = function (c, p) { var x = SPEC[c].x; return x.log ? Math.log(p / x.lo) / Math.log(x.hi / x.lo) : (p - x.lo) / (x.hi - x.lo); };
  var Ps = function (c, s) { var x = SPEC[c].x; return x.log ? x.lo * Math.pow(x.hi / x.lo, s) : x.lo + (x.hi - x.lo) * s; };
  var Ys = function (c, y) { var o = SPEC[c].y; return o.log ? Math.log(y / o.lo) / Math.log(o.hi / o.lo) : (y - o.lo) / (o.hi - o.lo); };

  /* ---------- stage ---------- */
  var svg = q('.f2s-svg'), S = {};
  [].forEach.call(svg.querySelectorAll('[data-s]'), function (n) { S[n.getAttribute('data-s')] = n; });
  var chg = [].slice.call(svg.querySelectorAll('.f2s-ch'));
  var chords = []; for (var ci = 0; S['c4c' + ci]; ci++) chords.push(S['c4c' + ci]);
  var YB = K.YB, KX = K.KX, KY = K.KY, DV = K.DV, U0 = K.U0, U1 = K.U1, UC = K.UC, VC = K.VC;
  var P = function (u, v, w) { return [u + KX * v, YB - KY * v + w]; };
  var r1 = function (x) { return Math.round(x * 10) / 10; };
  var pd = function (a, close) { var s = ''; for (var i = 0; i < a.length; i++) s += (i ? 'L' : 'M') + r1(a[i][0]) + ' ' + r1(a[i][1]); return close ? s + 'Z' : s; };
  var set = function (n, k, v) { if (n && n['_' + k] !== v) { n['_' + k] = v; n.setAttribute(k, v); } };
  var setD = function (n, d) { set(n, 'd', d); };
  var setO = function (n, v) { if (n && n._o !== v) { n._o = v; n.style.opacity = v; } };     // style, so that it wins over the stylesheet
  var base = { D: K.DPURE, hor: 0 };
  var drawBase = function (D, hor, grid) {
    var y = YB + D, fr = P(U1, 0, 0), br = P(U1, DV, 0), bl = P(U0, DV, 0);
    var front = 'M' + U0 + ' ' + YB + 'H' + U1 + 'V' + r1(y) + 'H' + U0 + 'Z';
    setD(S.front, front); setD(S.frontT, front); setD(S.clipf, front);
    setO(S.front, (1 - hor).toFixed(3)); setO(S.frontT, hor.toFixed(3));
    setD(S.side, pd([fr, br, [br[0], br[1] + D], [fr[0], fr[1] + D]], true));
    setD(S.edges, 'M' + r1(fr[0]) + ' ' + r1(fr[1]) + 'V' + r1(fr[1] + D) + 'M' + r1(br[0]) + ' ' + r1(br[1]) + 'V' + r1(br[1] + D) + 'M' + U0 + ' ' + YB + 'V' + r1(y));
    set(S.edge1, 'stop-opacity', (0.3 * hor).toFixed(3));
    set(S.clipt, 'height', r1(D));
    setO(S.hor, hor.toFixed(3));
    if (hor > 0.001) {
      setD(S.heat, 'M' + U0 + ' ' + r1(y - 64) + 'H' + U1 + 'V' + r1(y) + 'H' + U0 + 'Z');
      setD(S.floor, pd([P(U0, 0, D), P(U1, 0, D), P(U1, DV, D), P(U0, DV, D)], true));
      setD(S.floorl, pd([P(U0, 0, D), P(U1, 0, D), P(U1, DV, D)]));
      var g = '', sp = grid * D;
      if (sp > 4) {
        for (var u = U0 + sp; u < U1 - 1; u += sp) { var a = P(u, 0, D), b = P(u, DV, D); g += 'M' + r1(a[0]) + ' ' + r1(a[1]) + 'L' + r1(b[0]) + ' ' + r1(b[1]); }
        for (var v = sp; v < DV - 1; v += sp) { var c = P(U0, v, D), e = P(U1, v, D); g += 'M' + r1(c[0]) + ' ' + r1(c[1]) + 'L' + r1(e[0]) + ' ' + r1(e[1]); }
      }
      setD(S.fgrid, g);
    }
    set(S.lbulk, 'x', U0 + 8); set(S.lbulk, 'y', r1(y - 10)); setO(S.lbulk, (1 - hor).toFixed(2));
    set(S.lhor, 'x', U1 - 8); set(S.lhor, 'y', r1(y - 10)); setO(S.lhor, hor.toFixed(2));
    setD(S.ax, 'M12 ' + YB + 'V' + r1(y - 4)); setD(S.axh, 'M8.5 ' + r1(y - 9) + 'L12 ' + r1(y - 2) + 'L15.5 ' + r1(y - 9));
    set(S.axz, 'y', r1(YB + D / 2)); set(S.axir, 'y', r1(y + 12));
  };
  // depth of the bulk drawn and presence of the horizon for each entry (01-04 pure AdS, 05-06 black brane)
  var target = function (c, p) { return c === 4 ? { D: 120 / p, hor: 1, g: 0.5 } : c === 5 ? { D: 100, hor: 1, g: 0.5 } : { D: K.DPURE, hor: 0, g: 0.5 }; };
  var GR = [1, 0, 0, 0, 1, 0.45];
  var drawCh = function (c, p, t) {
    var i, a, pts;
    if (c === 0) {
      var rho = 0.5 * Math.pow(p, -0.25), wc = K.Z1 * Math.cosh(rho), rr = K.Z1 * Math.sinh(rho);
      pts = [];
      for (i = 0; i <= 120; i++) {
        a = 2 * Math.PI * i / 120;
        var rq = rr * (1 + 0.1 * Math.sin(3 * a + 1.9 * t) + 0.06 * Math.sin(5 * a - 2.6 * t + 1) + 0.035 * Math.sin(8 * a + 3.3 * t));
        pts.push(P(UC + rq * Math.cos(a), VC, wc + rq * Math.sin(a)));
      }
      var dS = pd(pts, true); setD(S.c1s, dS); setD(S.c1g, dS);
      var cp = P(UC, VC, wc); set(S.c1p, 'cx', r1(cp[0])); set(S.c1p, 'cy', r1(cp[1]));
      set(S.c1p, 'r', r1(Math.max(0, Math.min(1, (14 - rr) / 9)) * 12));
      var lp = P(UC + rr * 0.72 + 7, VC, wc - rr * 0.72 - 3); set(S.c1l, 'x', r1(lp[0])); set(S.c1l, 'y', r1(lp[1]));
    } else if (c === 1) {
      var zc = 28 * p, cw = zc * Math.cosh(0.6), rb = zc * Math.sinh(0.6), cb = P(UC, VC, cw);
      [S.c2b, S.c2o].forEach(function (n) {
        set(n, 'cx', r1(cb[0])); set(n, 'cy', r1(cb[1])); set(n, 'rx', r1(1.1166 * rb)); set(n, 'ry', r1(rb));
        set(n, 'transform', 'rotate(-40.1 ' + r1(cb[0]) + ' ' + r1(cb[1]) + ')');
      });
      pts = []; for (i = 0; i <= 48; i++) { a = 2 * Math.PI * i / 48; pts.push(P(UC + rb * Math.cos(a), VC + rb * Math.sin(a), 0)); }
      setD(S.c2sh, pd(pts, true));
      var top = P(UC, VC, 0), bot = P(UC, VC, Math.max(0, cw - rb)); setD(S.c2d, 'M' + r1(top[0]) + ' ' + r1(top[1]) + 'V' + r1(bot[1]));
      set(S.c2l, 'x', r1(cb[0] + 1.12 * rb + 8)); set(S.c2l, 'y', r1(cb[1] + 4));
      var ep = P(UC + rb, VC - rb * 0.2, 0); set(S.c2e, 'x', r1(ep[0] + 7)); set(S.c2e, 'y', r1(ep[1] + 4));
    } else if (c === 2) {
      var x0 = P(UC, VC, 0), LV = [0.5, 0.22, 0.1, 0.045, 0.02], OP = [0.95, 0.75, 0.55, 0.38, 0.24], ak;
      for (i = 0; i < 5; i++) {
        ak = 23 * Math.pow(LV[i], -1 / p);
        set(S['c3r' + i], 'cy', r1(x0[1] + ak)); set(S['c3r' + i], 'r', r1(ak)); set(S['c3r' + i], 'stroke-opacity', OP[i]);
        set(S['c3f' + i], 'cy', r1(x0[1] + ak)); set(S['c3f' + i], 'r', r1(ak));
      }
      var BR = [0.5, 0.15, 0.04];
      for (i = 0; i < 3; i++) { var Rr = 10 * Math.pow(BR[i], -1 / (2 * p)); set(S['c3e' + i], 'rx', r1(1.0762 * Rr)); set(S['c3e' + i], 'ry', r1(0.2977 * Rr)); set(S['c3e' + i], 'stroke-opacity', [0.8, 0.5, 0.28][i]); }
      var a2 = 23 * Math.pow(LV[2], -1 / p);
      set(S.c3l, 'x', r1(Math.min(560, x0[0] + a2 * 0.94 + 8))); set(S.c3l, 'y', r1(Math.min(236, x0[1] + a2 + a2 * 0.34 + 4)));
    } else if (c === 3) {
      var sg = Math.max(0, Math.min(1, Math.log(Math.max(p, 1)) / Math.log(40)));
      setO(S.c4h, (0.07 + 0.93 * sg).toFixed(3));
      var nm = nmean(p);
      for (i = 0; i < chords.length; i++) setO(chords[i], (0.85 * Math.max(0, Math.min(1, nm - i))).toFixed(3));
    } else if (c === 4) {
      var Dh = 120 / p, hx = P(470, VC, 0), hb = P(470, VC, Dh);
      setD(S.c5d, 'M' + r1(hx[0]) + ' ' + r1(hx[1] + 3) + 'V' + r1(hb[1] - 2));
      set(S.c5l, 'x', r1(hx[0] + 7)); set(S.c5l, 'y', r1((hx[1] + hb[1]) / 2 + 4));
      setO(S.tint, (0.02 + 0.1 * (p - 0.75) / 2.25).toFixed(3));
    } else if (c === 5) {
      var row = rtRow(p), A = RT.xs[row.i], B = RT.xs[row.i + 1], w = row.w, Dz = 100, half = p * Math.PI * Dz / 2, prof = [];
      for (i = 0; i < RT.S.length; i++) prof.push([(A[i] * (1 - w) + B[i] * w) * half, row.q * RT.S[i] * Dz]);
      var curve = function (v) { var o = [], j; for (j = 0; j < prof.length; j++) o.push(P(UC - prof[j][0], v, prof[j][1])); for (j = prof.length - 1; j >= 0; j--) o.push(P(UC + prof[j][0], v, prof[j][1])); return o; };
      var fr0 = curve(12), bk = curve(116);
      setD(S.c6c, pd(fr0)); setD(S.c6k, pd(bk));
      setD(S.c6f, pd([fr0[0]].concat(bk, [fr0[fr0.length - 1]], fr0.slice().reverse()), true));
      setD(S.c6b, pd([P(UC - half, 12, 0), P(UC + half, 12, 0), P(UC + half, 116, 0), P(UC - half, 116, 0)], true));
      var g6 = '';
      [0, 20, 32, 40].forEach(function (j) { [-1, 1].forEach(function (sg) { var m = P(UC + sg * prof[j][0], 12, prof[j][1]), n = P(UC + sg * prof[j][0], 116, prof[j][1]);
        g6 += 'M' + r1(m[0]) + ' ' + r1(m[1]) + 'L' + r1(n[0]) + ' ' + r1(n[1]); }); });
      setD(S.c6g, g6);
      var la = P(UC, 116, 0); set(S.c6a, 'x', r1(la[0] + 6)); set(S.c6a, 'y', r1(la[1] - 5));
      var gm = P(UC + prof[26][0], 12, prof[26][1]); set(S.c6l, 'x', r1(gm[0] + 9)); set(S.c6l, 'y', r1(gm[1] + 5));
      setO(S.tint, '0.03');
    }
  };
  var stageCh = -1;
  var showCh = function (c) {
    if (c === stageCh) return; stageCh = c;
    chg.forEach(function (g, i) { g.classList.toggle('is-on', i === c); });
    svg.setAttribute('data-ch', String(c));
    if (c !== 4 && c !== 5) setO(S.tint, '0');
  };

  /* ---------- the explorer clock: per entry a hold, a sweep and a hold ---------- */
  var DUR = 10, H0 = 0.09, H1 = 0.83;
  var ease = function (x) { return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  var sweep = function (s) { return s <= H0 ? 0 : s >= H1 ? 1 : ease((s - H0) / (H1 - H0)); };
  var unsweep = function (y) { var lo = 0, hi = 1; for (var k = 0; k < 40; k++) { var m = (lo + hi) / 2; if (ease(m) < y) lo = m; else hi = m; } return H0 + (H1 - H0) * (lo + hi) / 2; };
  var st = { ch: 0, s: 0, x: 0, playing: false, hold: false };       // x: position of the parameter on its axis, 0..1
  var pOf = function () { return Ps(st.ch, st.x); };

  /* ---------- explorer and readout ---------- */
  var el = { ph: q('.f2d-ph'), dot: q('.f2d-ph-d'), pill: q('.f2d-ph-t'), box: q('.f2d-plotbox'), axis: q('.f2d-axis'), scrub: q('.f2d-scrub'),
             hov: q('.f2d-hov'), tip: q('.f2d-tip'), play: q('.f2d-play'), story: q('.f2d-story'), now: q('.f2d-now'), step: q('.f2d-step') };
  var V = {}; qa('[data-v]').forEach(function (n) { V[n.dataset.v] = n; });
  var put = function (k, s) { var n = V[k]; if (n && n._s !== s) { n._s = s; n.textContent = s; } };
  var putH = function (k, s) { var n = V[k]; if (n && n._s !== s) { n._s = s; n.innerHTML = s; } };
  var chb = qa('.f2d-chb'), bars = chb.map(function (b) { return b.querySelector('.f2d-chb-bar i'); }), drs = qa('.f2d-dr');
  var byCh = function (sel) { return qa(sel); };
  var PL = byCh('.f2d-pl'), GL = byCh('.f2d-g'), TK = byCh('.f2d-tks'), LG = byCh('.f2d-leg'), SR = qa('.f2d-src span');
  var TKS = TK.map(function (g) { return [].slice.call(g.querySelectorAll('.f2d-tk')).map(function (n) { n._x = parseFloat(n.style.left) / 100; return n; }); });
  var geo = { w: 1, h: 1, aw: 1 };
  var measure = function () { geo.w = el.box.clientWidth; geo.h = el.box.clientHeight; geo.aw = el.axis.clientWidth; };
  if ('ResizeObserver' in window) new ResizeObserver(function () { if (!ov.hidden) { measure(); force = true; frame(); } }).observe(el.box);
  var COL = ['#e3e9ef', '#90c4ec', '#8ff0ea', '#e3f1fc', '#e98b72', '#f2bf45'];
  var last = { ch: -1, beat: -1, sl: -1 }, force = true, tickN = 0;
  var numsOf = function (c, p) {
    if (c === 0) return [fl(p), nf(Math.pow(p, 0.25), 2), nf(Math.pow(p, -0.5), 3)];
    if (c === 1) return [nf(p, 2), nf(1 / p, 2), nf(2 * Math.sinh(0.6) * p, 2)];
    if (c === 2) return [nf(p, 2), nf(p * (p - 4), 2), nf(Math.abs(p - 2), 2)];
    if (c === 3) return [fl(p), nf(lnW(p), 2), nf(nmean(p), 2)];
    if (c === 4) return [nf(p, 2), nf(1 / p, 2), nf(FN[4](p), 1)];
    var row = rtRow(p); return [nf(p, 2), nf(row.q, 3), nf(row.r, 3)];
  };
  var pillOf = function (c, p) { return CH[c].x + ' = ' + (c === 0 || c === 3 ? fl(p) : nf(p, 2)); };
  var tagV = function (c, p) {
    if (c === 0) return '= ' + nf(Math.pow(p, -0.25), 2);
    if (c === 2) return '= ' + nf(p * (p - 4), 2);
    if (c === 3) { var lw = lnW(p); if (lw < Math.log(1000)) return '= ' + nf(Math.exp(lw), lw < Math.log(10) ? 3 : 1); var e = Math.floor(lw / Math.LN10); return '= ' + nf(Math.exp(lw - e * Math.LN10), 1) + ' × 10' + sup(e); }
    return '';
  };
  var SUP = '⁰¹²³⁴⁵⁶⁷⁸⁹'; var sup = function (n) { return String(n).split('').map(function (d) { return SUP[+d]; }).join(''); };
  var beatOf = function (c, p) { var B = CH[c].beats, b = 0; for (var i = 1; i < B.length; i++) if (p >= B[i].at) b = i; return b; };
  var dotsOf = function (Z) { var s = ''; for (var i = 1; i <= Z.n; i++) s += '<i class="' + (i < Z.i ? 'is-done' : i === Z.i ? 'is-on' : '') + '"></i>'; return s; };
  var swapT = 0, shown = null;
  var fillStory = function (Z, dots) { putH('stk2', STEPF.replace('{i}', '<b>' + Z.i + '</b>').replace('{n}', '<b>' + Z.n + '</b>')); putH('dots2', dots); putH('stt2', Z.t); putH('say', Z.say); shown = Z; };
  var story = function (Z, dots) {
    clearTimeout(swapT);
    if (reduce || !shown || !st.playing) { el.story.classList.remove('is-swap'); fillStory(Z, dots); return; }
    el.story.classList.add('is-swap');
    swapT = setTimeout(function () { fillStory(Z, dots); el.story.classList.remove('is-swap'); }, 150);
  };
  var fitStory = function () {
    var say = V.say, w = say.clientWidth; if (!w) return;
    var probe = say.cloneNode(false); probe.removeAttribute('data-v');
    probe.style.cssText = 'position:absolute;visibility:hidden;left:0;top:0;min-height:0;margin:0;width:' + w + 'px';
    say.parentNode.appendChild(probe);
    var h = 0; CH.forEach(function (c) { c.beats.forEach(function (Z) { probe.innerHTML = Z.say; h = Math.max(h, probe.offsetHeight); }); });
    probe.remove(); say.style.minHeight = h + 'px';
  };
  if ('ResizeObserver' in window) new ResizeObserver(function () { if (!ov.hidden) fitStory(); }).observe(el.now);

  var t0 = performance.now(), tNow = 0;
  var render = function () {
    var c = st.ch, p = pOf(), C = CH[c];
    if (c !== last.ch) {
      last.ch = c; last.beat = -1; force = true;
      showCh(c);
      [PL, GL, TK, LG, SR].forEach(function (L) { L.forEach(function (n, i) { n.classList.toggle('is-on', i === c); }); });
      chb.forEach(function (b, i) { b.classList.toggle('is-on', i === c); b.setAttribute('aria-pressed', i === c ? 'true' : 'false'); });
      drs.forEach(function (b, i) { b.classList.toggle('is-on', i === c); });
      ov.style.setProperty('--c', COL[c]);
      put('chn', ['01', '02', '03', '04', '05', '06'][c]); putH('cht', C.t); putH('sub', C.sub);
      putH('tagk', C.tag[0]); putH('tagf', C.tag[1]); putH('tagn', C.tag[2]);
      for (var j = 0; j < 3; j++) putH('n' + j + 'k', C.nums[j][0]);
      el.scrub.setAttribute('aria-label', C.rail + ': ' + C.x.replace(/<[^>]+>/g, ''));
    }
    var b = beatOf(c, p);
    if (b !== last.beat) {
      last.beat = b; var Z = C.beats[b], dots = dotsOf(Z);
      put('stch', ['01', '02', '03', '04', '05', '06'][c] + ' ' + C.rail);
      putH('stk', STEPF.replace('{i}', '<b>' + Z.i + '</b>').replace('{n}', '<b>' + Z.n + '</b>')); putH('stt', Z.t); putH('dots', dots);
      story(Z, dots);
    }
    // rail progress, playhead, marker on the curve (compositor only)
    for (var k = 0; k < 6; k++) { var f = k < c ? 1 : k > c ? 0 : st.s; if (bars[k]._f !== f) { bars[k]._f = f; bars[k].style.transform = 'scaleX(' + f.toFixed(4) + ')'; } }
    var x = Xs(c, p), yv = Ys(c, FN[c](p));
    el.ph.style.transform = 'translate3d(' + (x * geo.w).toFixed(2) + 'px,0,0)';
    el.dot.style.transform = 'translateY(' + (geo.h * (1 - Math.max(-0.02, Math.min(1.02, yv)))).toFixed(1) + 'px)';
    var pw = el.pill.offsetWidth || 60, px = Math.max(0, Math.min(geo.aw - pw, x * geo.aw - pw / 2));
    el.pill.style.transform = 'translate3d(' + px.toFixed(1) + 'px,0,0)';
    // the bulk: depth eases towards that of the entry (smooth across a change of entry)
    var T = target(c, p), dt = Math.min(0.1, tNow - (base.t || tNow)); base.t = tNow;
    var kk = dt > 0 ? 1 - Math.exp(-dt / 0.16) : 1;
    if (force && last.snap) { kk = 1; last.snap = false; }
    base.D += (T.D - base.D) * kk; base.hor += (T.hor - base.hor) * kk;
    if (Math.abs(T.D - base.D) < 0.05) base.D = T.D; if (Math.abs(T.hor - base.hor) < 0.002) base.hor = T.hor;
    drawBase(base.D, base.hor, T.g);
    setO(S.fgrid, String(GR[c]));
    drawCh(c, p, tNow);
    // numbers: refreshed on every second frame while playing
    if (st.playing && !force && (++tickN % 2)) return;
    force = false;
    var N = numsOf(c, p); for (var j2 = 0; j2 < 3; j2++) put('n' + j2, N[j2]);
    putH('tagv', tagV(c, p));
    var ps = pillOf(c, p); if (el.pill._s !== ps) { el.pill._s = ps; el.pill.innerHTML = ps; }
    var tk = TKS[c], pc = px + pw / 2;
    for (var ti = 0; ti < tk.length; ti++) { var hid = Math.abs(tk[ti]._x * geo.aw - pc) < pw / 2 + 12; if (tk[ti]._h !== hid) { tk[ti]._h = hid; tk[ti].style.opacity = hid ? '0' : ''; } }
    var sv = Math.round(x * 100);
    if (sv !== last.sl) { last.sl = sv; el.scrub.setAttribute('aria-valuenow', String(sv)); el.scrub.setAttribute('aria-valuetext', ps.replace(/<[^>]+>/g, '') + ', ' + C.beats[b].t); }
  };
  var settled = function () { return Math.abs(target(st.ch, pOf()).D - base.D) < 0.05 && Math.abs(target(st.ch, pOf()).hor - base.hor) < 0.002; };
  var raf = 0, prevT = 0;
  var loop = function (now) {
    raf = 0; if (ov.hidden) return;
    var dt = Math.min(0.1, (now - (prevT || now)) / 1000); prevT = now; tNow = (now - t0) / 1000;
    if (st.playing && !st.hold) {
      st.s += dt / DUR;
      if (st.s >= 1) { st.s -= 1; st.ch = (st.ch + 1) % 6; }
      st.x = sweep(st.s);
    }
    render();
    if (st.playing || (st.ch === 0 && !reduce) || !settled()) raf = requestAnimationFrame(loop);     // the string of 01 keeps vibrating
    else prevT = 0;
  };
  var frame = function () { if (!raf && !ov.hidden) { prevT = 0; raf = requestAnimationFrame(loop); } };
  var setPlay = function (on) {
    st.playing = !!on; ov.classList.toggle('is-paused', !on);
    el.play.setAttribute('aria-label', on ? TXT.pause : TXT.play); put('state', on ? TXT.playing : TXT.paused);
    force = true; frame();
  };
  var goCh = function (c, x) {
    st.ch = c; st.x = x === undefined ? 0 : x; st.s = x === undefined ? 0 : (x <= 0 ? 0 : x >= 1 ? H1 : unsweep(x)); force = true; frame();
  };

  /* ---------- transport: play, entries, dragging, hover values, keys ---------- */
  el.play.addEventListener('click', function () { setPlay(!st.playing); });
  chb.forEach(function (b, i) { b.addEventListener('click', function () { goCh(i, reduce ? 0.5 : undefined); if (!reduce) setPlay(true); }); });
  drs.forEach(function (b, i) { b.addEventListener('click', function () { goCh(i, reduce ? 0.5 : undefined); if (!reduce) setPlay(true);
    if (!wide.matches) { var sc = scr(); sc.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); } }); });
  var xAt = function (e) { var r = R(el.box); return Math.min(1, Math.max(0, (e.clientX - r.left) / r.width)); };
  var dragging = false;
  el.scrub.addEventListener('pointerdown', function (e) {
    if (e.button !== undefined && e.button > 0) return;
    dragging = true; st.hold = true; el.hov.classList.remove('is-on');
    try { el.scrub.setPointerCapture(e.pointerId); } catch (_) {}
    goCh(st.ch, xAt(e)); e.preventDefault(); el.scrub.focus({ preventScroll: true });
  });
  var hovRaf = 0, hovE = null;
  var hover = function () {
    hovRaf = 0; if (!hovE || dragging) return;
    var x = xAt(hovE), c = st.ch, p = Ps(c, x), rows = [], T = TIP[c];
    var row = function (l, v) { rows.push('<span><u>' + l + '</u><em>' + v + '</em></span>'); };
    if (c === 0) { row(T[0][0], nf(Math.pow(p, -0.25), 3)); row(T[1][0], nf(Math.pow(p, 0.25), 3)); }
    else if (c === 1) { row(T[0][0], nf(1 / p, 3)); row(T[1][0], nf(2 * Math.sinh(0.6) * p, 3)); }
    else if (c === 2) { row(T[0][0], nf(p * (p - 4), 3)); row(T[1][0], nf(Math.abs(p - 2), 3)); }
    else if (c === 3) { row(T[0][0], nf(lnW(p), 3)); row(T[1][0], nf(p / 8, 3)); if (p >= 3) row(T[2][0], nf(Math.sqrt(p) - 0.75 * Math.log(p) + 0.5 * Math.log(2 / Math.PI), 3)); }
    else if (c === 4) { row(T[0][0], nf(FN[4](p), 2)); row(T[1][0], nf(2 * Math.PI * Math.PI / 3 * p * p * p, 2)); row(T[2][0], nf(0.75, 2)); }
    else { var rr = rtRow(p); row(T[0][0], nf(rr.r, 3)); row(T[1][0], nf(rr.q, 4)); }
    el.tip.innerHTML = '<b>' + pillOf(c, p) + '</b>' + rows.join('');
    el.hov.style.left = (x * 100).toFixed(2) + '%';
    el.hov.classList.toggle('is-flip', x > 0.6); el.hov.classList.add('is-on');
  };
  el.scrub.addEventListener('pointermove', function (e) {
    if (dragging) { goCh(st.ch, xAt(e)); return; }
    if (e.pointerType === 'touch') return;
    hovE = e; if (!hovRaf) hovRaf = requestAnimationFrame(hover);
  });
  el.scrub.addEventListener('pointerleave', function () { hovE = null; el.hov.classList.remove('is-on'); });
  var endDrag = function () { if (dragging) { dragging = false; st.hold = false; frame(); } };
  ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (t) { el.scrub.addEventListener(t, endDrag); });
  el.scrub.addEventListener('keydown', function (e) {
    var step = { ArrowRight: 0.01, ArrowUp: 0.01, ArrowLeft: -0.01, ArrowDown: -0.01, PageUp: 0.1, PageDown: -0.1 }[e.key];
    if (step !== undefined) { e.preventDefault(); setPlay(false); goCh(st.ch, Math.min(1, Math.max(0, st.x + step))); }
    else if (e.key === 'Home') { e.preventDefault(); setPlay(false); goCh(st.ch, 0); }
    else if (e.key === 'End') { e.preventDefault(); setPlay(false); goCh(st.ch, 1); }
  });

  /* ---------- section navigation ---------- */
  var shell = q('.f2d-shell'), bd = q('.f2d-bd'), body = q('.f2d-body'), right = q('.f2d-right'), stage = q('.f2d-stage'), btnClose = q('.f2d-close');
  var wide = window.matchMedia('(min-width: 1081px)');
  var scr = function () { return wide.matches ? right : body; };
  var navs = qa('.f2d-nav button');
  var secTop = function (id) { var sc = scr(), n = document.getElementById(id); return Math.max(0, sc.scrollTop + R(n).top - R(sc).top - 6); };
  navs.forEach(function (b) { b.addEventListener('click', function () {
    var sc = scr(); sc.scrollTo({ top: b.dataset.go === 'f2d-top' && wide.matches ? 0 : secTop(b.dataset.go), behavior: reduce ? 'auto' : 'smooth' });
  }); });
  var spy = function () {
    var sc = scr(), y = sc.scrollTop + sc.clientHeight * 0.35, cur = navs[0];
    navs.forEach(function (b) { if (secTop(b.dataset.go) <= y) cur = b; });
    if (sc.scrollTop + sc.clientHeight >= sc.scrollHeight - 4 && sc.scrollTop > 40) cur = navs[navs.length - 1];
    navs.forEach(function (b) { b.classList.toggle('is-on', b === cur); });
  };
  [body, right].forEach(function (n) { n.addEventListener('scroll', spy, { passive: true }); });

  /* ---------- opening and closing: the picture of the card becomes the stage ---------- */
  var board = card.querySelector('.f2c'), fig = board.querySelector('.f2c-svg'), btnOpen = card.querySelector('.f2x-open');
  var hits = [].slice.call(board.querySelectorAll('.f2c-hit, .f2c-dc'));
  var EASE = 'cubic-bezier(.22,.8,.16,1)', DURA = 760;
  var busy = false, back = null, opening = null, pendingClose = false, quietT = 0, hotT = 0;
  var quiet = function (on) {
    var de = document.documentElement; clearTimeout(quietT);
    if (on) { ov.classList.add('is-solid'); quietT = setTimeout(function () { if (!ov.hidden && ov.classList.contains('is-solid')) de.classList.add('f2d-on'); }, 440); }
    else { de.classList.remove('f2d-on'); ov.classList.remove('is-solid'); }
  };
  var inset = function (r, s, rad) { return 'inset(' + (r.top - s.top) + 'px ' + (s.right - r.right) + 'px ' + (s.bottom - r.bottom) + 'px ' + (r.left - s.left) + 'px round ' + rad + 'px)'; };
  var map = function (from, to) { return 'translate(' + (from.left - to.left) + 'px,' + (from.top - to.top) + 'px) scale(' + (from.width / to.width) + ')'; };
  var extras = function () { return qa('[data-in]'); };
  var lock = function (on) {
    var de = document.documentElement;
    if (on) { var w = window.innerWidth - de.clientWidth; de.style.overflow = 'hidden'; if (w > 0) de.style.paddingRight = w + 'px'; }
    else { de.style.overflow = ''; de.style.paddingRight = ''; }
  };
  var all = function (anims, done) { if (!anims.length) { done(); return; } Promise.all(anims.map(function (a) { return a.finished.catch(function () {}); })).then(done); };
  var hot = function (k) { if (k) board.setAttribute('data-hot', k); else board.removeAttribute('data-hot'); };
  var ghost = function (r) {
    // a copy of the picture in its own size container, so that every cqi length resolves exactly as in the card
    var w = document.createElement('div'); w.className = 'f2x-ghost'; w.setAttribute('aria-hidden', 'true');
    w.style.left = r.left + 'px'; w.style.top = r.top + 'px'; w.style.width = r.width + 'px';
    var g = fig.cloneNode(true); g.innerHTML = g.innerHTML.replace(/f2k-/g, 'f2g-');
    var box = document.createElement('div'); box.className = 'f2c'; box.style.margin = '0'; box.appendChild(g);
    w.appendChild(box); document.body.appendChild(w); return w;
  };
  var KEYS = ['', '', 'f', 'w', 't', 'r'];
  function open(c) {
    if (busy || !ov.hidden) return;
    busy = true; back = document.activeElement; clearTimeout(hotT);
    var r0 = R(fig), c0 = R(card);
    lock(true); ov.hidden = false; body.scrollTop = 0; right.scrollTop = 0; hot(null);
    last.ch = -1; last.snap = true; force = true; shown = null;
    measure(); fitStory();
    goCh(c, reduce ? 0.5 : undefined); base.D = target(c, pOf()).D; base.hor = target(c, pOf()).hor;
    setPlay(!reduce); render(); spy();
    btnClose.focus({ preventScroll: true });
    if (reduce) { busy = false; quiet(true); return; }
    var sh = R(shell), s1 = R(stage);
    var gh = ghost(r0);
    fig.style.visibility = 'hidden';
    var o = { duration: DURA, easing: EASE, fill: 'forwards' }, lin = { duration: DURA, easing: 'linear', fill: 'forwards' };
    var anims = [
      shell.animate([{ clipPath: inset(c0, sh, 16) }, { clipPath: 'inset(0px 0px 0px 0px round 22px)' }], { duration: DURA, easing: EASE }),
      shell.animate([{ opacity: 0 }, { opacity: 1, offset: 0.26 }, { opacity: 1 }], { duration: DURA, easing: 'linear' }),
      stage.animate([{ transform: map(r0, s1), transformOrigin: '0 0' }, { transform: 'none', transformOrigin: '0 0' }], { duration: DURA, easing: EASE }),
      stage.animate([{ opacity: 0 }, { opacity: 0, offset: 0.12 }, { opacity: 1, offset: 0.55 }, { opacity: 1 }], { duration: DURA, easing: 'linear' }),
      gh.animate([{ transform: 'none' }, { transform: map(s1, r0) }], o),
      gh.animate([{ opacity: 1 }, { opacity: 1, offset: 0.16 }, { opacity: 0, offset: 0.58 }, { opacity: 0 }], lin),
      bd.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 520, easing: 'ease-out' })
    ];
    extras().forEach(function (n, k) {
      anims.push(n.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 560, delay: 300 + Math.min(k, 9) * 45, easing: EASE, fill: 'backwards' }));
    });
    opening = anims;
    all(anims, function () { gh.remove(); busy = false; opening = null; if (pendingClose) { pendingClose = false; close(); } else quiet(true); });
  }
  function close() {
    if (opening) { pendingClose = true; opening.forEach(function (a) { try { a.finish(); } catch (e) {} }); return; }
    if (busy || ov.hidden) return;
    busy = true; quiet(false);
    var kh = KEYS[st.ch];
    var finish = function () {
      ov.hidden = true; fig.style.visibility = ''; lock(false); busy = false; setPlay(false);
      if (back && back.focus) back.focus({ preventScroll: true });
      if (kh && !reduce && !board.matches(':hover')) { hot(kh); hotT = setTimeout(function () { if (!board.matches(':hover')) hot(null); }, 900); }
    };
    if (reduce) { finish(); return; }
    st.playing = false;
    var fade = extras().map(function (n) { return n.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 170, easing: 'ease-in', fill: 'forwards' }); });
    all(fade, function () {
      var c0 = R(card), r0 = R(fig), sh = R(shell), s1 = R(stage);
      var seen = s1.bottom > sh.top + 40 && s1.top < sh.bottom - 40;
      var gh = ghost(r0);
      var o = { duration: 700, easing: EASE, fill: 'forwards' }, lin = { duration: 700, easing: 'linear', fill: 'forwards' };
      var anims = [
        shell.animate([{ clipPath: 'inset(0px 0px 0px 0px round 22px)' }, { clipPath: inset(c0, sh, 16) }], o),
        shell.animate([{ opacity: 1 }, { opacity: 1, offset: 0.72 }, { opacity: 0 }], lin),
        bd.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 620, easing: 'ease-in', fill: 'forwards' })
      ];
      if (seen) {
        gh.style.transform = map(s1, r0);
        anims.push(
          stage.animate([{ transform: 'none', transformOrigin: '0 0' }, { transform: map(r0, s1), transformOrigin: '0 0' }], o),
          stage.animate([{ opacity: 1 }, { opacity: 1, offset: 0.2 }, { opacity: 0, offset: 0.6 }, { opacity: 0 }], lin),
          gh.animate([{ transform: map(s1, r0) }, { transform: 'none' }], o),
          gh.animate([{ opacity: 0 }, { opacity: 0, offset: 0.18 }, { opacity: 1, offset: 0.6 }, { opacity: 1 }], lin));
      } else {
        anims.push(stage.animate([{ opacity: 1 }, { opacity: 0, offset: 0.3 }, { opacity: 0 }], lin), gh.animate([{ opacity: 0 }, { opacity: 0, offset: 0.4 }, { opacity: 1 }], lin));
      }
      all(anims, function () { finish(); anims.concat(fade).forEach(function (a) { a.cancel(); }); gh.remove(); });
    });
  }
  btnOpen.addEventListener('click', function () { open(0); });
  btnClose.addEventListener('click', close);
  bd.addEventListener('click', close);
  hits.forEach(function (h) {
    var k = h.dataset.k, c = parseInt(h.dataset.ch, 10);
    h.addEventListener('pointerenter', function () { clearTimeout(hotT); hot(k); });
    h.addEventListener('pointerleave', function () { hot(null); });
    h.addEventListener('focus', function () { clearTimeout(hotT); hot(k); });
    h.addEventListener('blur', function () { if (!busy) hot(null); });
    h.addEventListener('click', function () { open(c); });
  });
  document.addEventListener('keydown', function (e) {
    if (ov.hidden) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); return; }
    var tag = e.target && e.target.tagName;
    if ((e.key === ' ' || e.key === 'k') && tag !== 'BUTTON' && tag !== 'A' && tag !== 'INPUT') { e.preventDefault(); setPlay(!st.playing); return; }
    if (e.key === 'Tab') {
      var f = qa('button, [href], [tabindex]:not([tabindex="-1"])').filter(function (n) { return n.getClientRects().length; });
      if (!f.length) return;
      var first = f[0], lastF = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); lastF.focus(); }
      else if (!e.shiftKey && document.activeElement === lastF) { e.preventDefault(); first.focus(); }
    }
  });
  // the page is hidden: nothing to draw
  document.addEventListener('visibilitychange', function () { if (document.hidden) { if (raf) cancelAnimationFrame(raf); raf = 0; } else frame(); });
})();
