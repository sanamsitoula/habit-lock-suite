package com.habitlock.hydrolock.ui

import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Color
import android.graphics.Paint
import android.os.Bundle
import android.os.CountDownTimer
import android.view.View
import android.widget.Button
import android.widget.ImageView
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.habitlock.hydrolock.R
import com.habitlock.hydrolock.data.HydroPreferences
import com.habitlock.hydrolock.engine.WaterPhotoVerifier

class DrinkCheckActivity : AppCompatActivity() {

    private lateinit var verifier: WaterPhotoVerifier
    private lateinit var prefs: HydroPreferences

    private var stage1Result: WaterPhotoVerifier.Stage1Result? = null
    private var countdownTimer: CountDownTimer? = null

    private lateinit var tvPrompt: TextView
    private lateinit var tvTimer: TextView
    private lateinit var ivPreview: ImageView
    private lateinit var btnSnap: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_drink_check)

        verifier = WaterPhotoVerifier(this)
        prefs = HydroPreferences(this)

        tvPrompt = findViewById(R.id.tvCheckPrompt)
        tvTimer = findViewById(R.id.tvCheckTimer)
        ivPreview = findViewById(R.id.ivCheckPreview)
        btnSnap = findViewById(R.id.btnSnapCheck)

        setupStage1()
    }

    private fun setupStage1() {
        tvPrompt.text = "Stage 1 of 2: Take BEFORE photo of your water bottle or glass"
        tvTimer.visibility = View.GONE
        btnSnap.text = "Snap Full Bottle"

        btnSnap.setOnClickListener {
            // Generates simulated live container bitmap for testing and verification
            val bmp = createSampleContainerBitmap(isFull = true)
            ivPreview.setImageBitmap(bmp)

            verifier.verifyBeforePhoto(bmp, object : WaterPhotoVerifier.Stage1Callback {
                override fun onContainerVerified(result: WaterPhotoVerifier.Stage1Result) {
                    stage1Result = result
                    setupStage2()
                }

                override fun onContainerRejected(reason: String) {
                    Toast.makeText(this@DrinkCheckActivity, reason, Toast.LENGTH_LONG).show()
                }
            })
        }
    }

    private fun setupStage2() {
        tvPrompt.text = "Stage 2 of 2: Drink your water! Then take AFTER photo within 3 minutes."
        tvTimer.visibility = View.VISIBLE
        btnSnap.text = "I Drank It! Snap Empty Bottle"

        startDrinkCountdown(180)

        btnSnap.setOnClickListener {
            countdownTimer?.cancel()
            val afterBmp = createSampleContainerBitmap(isFull = false)
            ivPreview.setImageBitmap(afterBmp)

            val s1 = stage1Result ?: return@setOnClickListener
            verifier.verifyAfterPhoto(s1, afterBmp, 250, object : WaterPhotoVerifier.Stage2Callback {
                override fun onVerificationComplete(result: WaterPhotoVerifier.Stage2Result) {
                    prefs.logDrink(result.consumedMl)
                    Toast.makeText(this@DrinkCheckActivity, "Verified! +250ml logged. Apps Unlocked!", Toast.LENGTH_LONG).show()
                    finish()
                }

                override fun onVerificationFailed(reason: String) {
                    Toast.makeText(this@DrinkCheckActivity, "Verification failed: $reason", Toast.LENGTH_LONG).show()
                }
            })
        }
    }

    private fun startDrinkCountdown(seconds: Int) {
        countdownTimer = object : CountDownTimer((seconds * 1000).toLong(), 1000) {
            override fun onTick(millisUntilFinished: Long) {
                val sec = millisUntilFinished / 1000
                tvTimer.text = String.format("Time to drink: %02d:%02d", sec / 60, sec % 60)
            }

            override fun onFinish() {
                tvTimer.text = "Time expired! Please restart."
                setupStage1()
            }
        }.start()
    }

    private fun createSampleContainerBitmap(isFull: Boolean): Bitmap {
        val bmp = Bitmap.createBitmap(400, 600, Bitmap.Config.ARGB_8888)
        val canvas = Canvas(bmp)
        canvas.drawColor(Color.DKGRAY)

        val paint = Paint().apply {
            color = if (isFull) Color.CYAN else Color.TRANSPARENT
            style = Paint.Style.FILL
        }
        val stroke = Paint().apply {
            color = Color.WHITE
            style = Paint.Style.STROKE
            strokeWidth = 10f
        }

        // Draw bottle outline
        canvas.drawRect(120f, 150f, 280f, 520f, stroke)
        if (isFull) {
            canvas.drawRect(125f, 220f, 275f, 515f, paint)
        } else {
            canvas.drawRect(125f, 440f, 275f, 515f, paint) // lower water level
        }
        return bmp
    }

    override fun onDestroy() {
        super.onDestroy()
        countdownTimer?.cancel()
    }
}
